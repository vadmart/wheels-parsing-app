import asyncio
import base64
import io
import json
import logging
import uuid

import xlsxwriter as xlsx
from typing import Optional, AsyncIterator

from ollama import Message, AsyncClient
from sqlmodel import Session

from backend.src.db.methods import get_actual_car_activities
from backend.src.db.new_models import engine
from backend.src.db.public_models import ActualCarActivityForLLM
from backend.src.type.models import CarActivityFilters

logger = logging.getLogger(__name__)


class OllamaGateway:
    def __init__(self, host: Optional[str] = "http://host.docker.internal:11434", timeout: int = 10, **kwargs):
        self.host = host
        if not self.host.startswith(("http://", "https://")):
            self.host = f"http://{self.host}"
        self.client = AsyncClient(host=host, timeout=timeout, **kwargs)
        self._messages: list[dict | Message] = [{"role": "system", "content": "You are a helpful assistant."}]
        self.selected_model = ""
        self._buffer = ""
        self._available_functions = {
            "create_file_with_actual_car_activities": self.create_file_with_actual_car_activities,
            "write_to_file": self.write_to_xlsx_file}


    async def get_models(self) -> list[str]:
        """
        Retrieves a list of models and throws an exception
        """
        resp = await self.client.list()
        models = resp.get("models", [])
        return [model.model for model in models]

    async def close(self):
        if hasattr(self.client, "_client"):
            await self.client._client.aclose()

    async def __aenter__(self) -> "OllamaGateway":
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()

    async def select_model(self):
        pass

    def create_file_with_actual_car_activities(self, filters: CarActivityFilters) -> io.BytesIO:
        """
        A function for creating file with actual car activities. Filters can be applied to form a limited set of records.
        """
        filters_data = json.loads(filters)
        validated_filters = CarActivityFilters.model_validate(filters_data)
        with Session(engine) as session:
            acas = get_actual_car_activities(session, filters=validated_filters)
            aca_models = [ActualCarActivityForLLM.model_validate(aca) for aca in acas]
            stream = self.write_to_xlsx_file(aca_models)
            return stream

    @staticmethod
    def write_to_xlsx_file(data: list[ActualCarActivityForLLM]) -> io.BytesIO:
        """
        A function for writing the information passed to it to a file with the XLSX extension
        """
        output_stream = io.BytesIO()
        workbook = xlsx.Workbook(output_stream, {"in_memory": True})
        bold = workbook.add_format({'bold': True})
        worksheet = workbook.add_worksheet("Actual Car Activities")
        headers = ["Ідентифікатор оголошення",
                   "Бренд автомобіля",
                   "Модель автомобіля",
                   "Рік випуску автомобіля",
                   "Статус",
                   "Діапазон радіусів дисків",
                   "Діапазон вильотів дисків",
                   "Діапазон ширин дисків",
                   "Кількість переглядів оголошення",
                   "Кількість додавань до 'Обраного' оголошення",
                   "Ціна"]
        worksheet.write_row(0, 0, headers, bold)
        for i, item in enumerate(data, start=1):
            worksheet.write(i, 0, item.announcement.external_announcement_id)
            worksheet.write(i, 1, item.announcement.car.car_brand_name)
            worksheet.write(i, 2, item.announcement.car.car_model_name)
            worksheet.write(i, 3, item.announcement.car.year_of_issue)
            worksheet.write(i, 4, "Новий" if item.announcement.is_new else "Вживаний")
            worksheet.write(i, 5,
                            f"{item.announcement.car.wheel_radii_range.wheel_min_radius} – {item.announcement.car.wheel_radii_range.wheel_max_radius}" if item.announcement.car.wheel_radii_range else "")
            worksheet.write(i, 6,
                            f"{item.announcement.car.wheel_ets_range.wheel_min_et} – {item.announcement.car.wheel_ets_range.wheel_max_et}" if item.announcement.car.wheel_ets_range else "")
            worksheet.write(i, 7,
                            f"{item.announcement.car.wheel_widths_range.wheel_min_width} – {item.announcement.car.wheel_widths_range.wheel_max_width}" if item.announcement.car.wheel_widths_range else "")
            worksheet.write(i, 8, item.views_amount)
            worksheet.write(i, 9, item.favorites_amount)
            worksheet.write(i, 10, item.price)
        workbook.close()
        return output_stream

    def __format_chunk(self, content: str) -> str:
        return f"data: {content}\n\n"

    async def chat(self, *args, **kwargs) -> AsyncIterator[str | bytes]:
        try:
            messages: list[Message] = kwargs["messages"]
        except KeyError:
            raise ValueError("Message is required")
        response = await self.client.chat(model=self.selected_model,
                                          messages=messages, stream=True,
                                          tools=[self.create_file_with_actual_car_activities], think=False)
        message_id = uuid.uuid4().hex
        async for chunk in response:
            # self._buffer += chunk.message.content
            if chunk.message.content is not None and chunk.message.content != "":
                yield json.dumps({"id": message_id, "role": "assistant", "content": chunk.message.content})
                await asyncio.sleep(0.1)
            if chunk.message.tool_calls:
                for tool in chunk.message.tool_calls:
                    # Ensure the function is available, and then call it
                    if function_to_call := self._available_functions.get(tool.function.name):
                        output = function_to_call(**tool.function.arguments)
                        if output:
                            if isinstance(output, io.BytesIO):
                                logger.info("AI: sending file chunks")
                                file_id = uuid.uuid4().hex
                                yield json.dumps({"id": file_id, "role": "file",
                                                  "content": base64.b64encode(output.getvalue()).decode('utf-8'),
                                                  "filetype": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                                  "filename": "data.xlsx"})
                                await asyncio.sleep(0.1)
                            else:
                                messages.append(
                                    Message(role="tool", content=json.dumps(output), tool_name=tool.function.name))
                        final_response = await self.client.chat(model="qwen3:8b", messages=messages, stream=True,
                                                                think=False)
                        async for final_chunk in final_response:
                            # self._buffer += final_chunk.message.content
                            yield json.dumps(
                                {"id": message_id, "role": "assistant", "content": final_chunk.message.content})
                            await asyncio.sleep(0.1)
                    else:
                        print('Функция', tool.function.name, 'не найдена')
