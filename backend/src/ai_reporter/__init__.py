import asyncio
import json
import uuid
import logging
import io
import base64
from typing import Optional, AsyncIterator

from fastapi.encoders import jsonable_encoder
from ollama import AsyncClient, Message
from sqlmodel import Session
from sqlmodel.ext.asyncio.session import AsyncSession
from backend.src.db.new_models import engine
from backend.src.db.methods import get_actual_car_activities, aget_actual_car_activities
from backend.src.db.public_models import ActualCarActivityForLLM
from backend.src.type.models import CarActivityFilters
import xlsxwriter as xlsx

logger = logging.getLogger(__name__)

from backend.src.helpers.singleton import SingletonMeta

ACTUAL_CAR_ACTIVITIES = [
    {'wheel_pcd': '5x114.3', 'wheel_min_radius': 15.0, 'wheel_max_radius': 17.0, 'wheel_min_et': 43.0,
     'wheel_max_et': 49.0, 'average_views': 163, 'max_views': 1594.0},
    {'wheel_pcd': '4x114.3', 'wheel_min_radius': 13.0, 'wheel_max_radius': 13.0, 'wheel_min_et': 53.0,
     'wheel_max_et': 53.0, 'average_views': 184, 'max_views': 254.0},
    {'wheel_pcd': '5x114.3', 'wheel_min_radius': 17.0, 'wheel_max_radius': 20.0, 'wheel_min_et': 43.5,
     'wheel_max_et': 54.0, 'average_views': 300, 'max_views': 979.0},
    {'wheel_pcd': '5x108', 'wheel_min_radius': 15.0, 'wheel_max_radius': 18.0, 'wheel_min_et': 46.0,
     'wheel_max_et': 52.5, 'average_views': 1753, 'max_views': 1753.0},
    {'wheel_pcd': '5x130', 'wheel_min_radius': 18.0, 'wheel_max_radius': 21.0, 'wheel_min_et': 53.0,
     'wheel_max_et': 59.0, 'average_views': 249, 'max_views': 249.0},
    {'wheel_pcd': '6x139.7', 'wheel_min_radius': 18.0, 'wheel_max_radius': 22.0, 'wheel_min_et': 50.0,
     'wheel_max_et': 60.0, 'average_views': 0, 'max_views': 0.0},
    {'wheel_pcd': '5x115', 'wheel_min_radius': 17.0, 'wheel_max_radius': 19.0, 'wheel_min_et': 42.0,
     'wheel_max_et': 52.0, 'average_views': 144, 'max_views': 373.0},
    {'wheel_pcd': '5x120', 'wheel_min_radius': 18.0, 'wheel_max_radius': 19.0, 'wheel_min_et': 45.0,
     'wheel_max_et': 52.0, 'average_views': 214, 'max_views': 214.0},
    {'wheel_pcd': '5x120', 'wheel_min_radius': 17.0, 'wheel_max_radius': 21.0, 'wheel_min_et': 32.0,
     'wheel_max_et': 51.0, 'average_views': 662, 'max_views': 712.0},
    {'wheel_pcd': '4x100', 'wheel_min_radius': 14.0, 'wheel_max_radius': 15.0, 'wheel_min_et': 36.0,
     'wheel_max_et': 36.0, 'average_views': 87, 'max_views': 87.0},
    {'wheel_pcd': '4x100', 'wheel_min_radius': 14.0, 'wheel_max_radius': 16.0, 'wheel_min_et': 40.0,
     'wheel_max_et': 45.0, 'average_views': 314, 'max_views': 381.0},
    {'wheel_pcd': '5x98', 'wheel_min_radius': 17.0, 'wheel_max_radius': 18.0, 'wheel_min_et': 32.0,
     'wheel_max_et': 35.0, 'average_views': 608, 'max_views': 608.0},
    {'wheel_pcd': '5x114.3', 'wheel_min_radius': 16.0, 'wheel_max_radius': 18.0, 'wheel_min_et': 40.0,
     'wheel_max_et': 47.0, 'average_views': 509, 'max_views': 610.0},
    {'wheel_pcd': '5x114.3', 'wheel_min_radius': 18.0, 'wheel_max_radius': 20.0, 'wheel_min_et': 50.0,
     'wheel_max_et': 50.0, 'average_views': 298, 'max_views': 577.0},
    {'wheel_pcd': '5x115', 'wheel_min_radius': 16.0, 'wheel_max_radius': 19.0, 'wheel_min_et': 45.0,
     'wheel_max_et': 46.0, 'average_views': 715, 'max_views': 2164.0}]


class LLMParserAsyncClient(AsyncClient, metaclass=SingletonMeta):
    def __init__(self, host: Optional[str] = "http://host.docker.internal:11434", **kwargs):
        super().__init__(host, **kwargs)
        self._messages: list[dict | Message] = [{"role": "system", "content": "You are a helpful assistant."}]
        self._model = "qwen3:8b"
        self._buffer = ""
        self._available_functions = {"create_file_with_actual_car_activities": self.create_file_with_actual_car_activities,
                                     "write_to_file": self.write_to_xlsx_file}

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
            worksheet.write(i, 5, f"{item.announcement.car.wheel_radii_range.wheel_min_radius} – {item.announcement.car.wheel_radii_range.wheel_max_radius}" if item.announcement.car.wheel_radii_range else "")
            worksheet.write(i, 6, f"{item.announcement.car.wheel_ets_range.wheel_min_et} – {item.announcement.car.wheel_ets_range.wheel_max_et}" if item.announcement.car.wheel_ets_range else "")
            worksheet.write(i, 7, f"{item.announcement.car.wheel_widths_range.wheel_min_width} – {item.announcement.car.wheel_widths_range.wheel_max_width}" if item.announcement.car.wheel_widths_range else "")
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
        response = await super().chat(model=self._model,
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
                                yield json.dumps({"id": file_id, "role": "file", "content": base64.b64encode(output.getvalue()).decode('utf-8'),
                                                  "filetype": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "filename": "data.xlsx"})
                                await asyncio.sleep(0.1)
                            else:
                                messages.append(
                                    Message(role="tool", content=json.dumps(output), tool_name=tool.function.name))
                        final_response = await super().chat(model="qwen3:8b", messages=messages, stream=True,
                                                            think=False)
                        async for final_chunk in final_response:
                            # self._buffer += final_chunk.message.content
                            yield json.dumps(
                                {"id": message_id, "role": "assistant", "content": final_chunk.message.content})
                            await asyncio.sleep(0.1)
                    else:
                        print('Функция', tool.function.name, 'не найдена')
        # self._messages.append({"role": "assistant", "content": self._buffer})
        # self._buffer = ""

# messages: list[dict | Message] = [{"role": "system", "content": "You are a helpful assistant."}]
#
#
# def get_data() -> list[dict[str, str | float | int]]:
#     """
#     Функция для получения данных по среднему и максимальному кол-вам просмотров на автомобильные диски
#     """
#     return ACTUAL_CAR_ACTIVITIES
#
#
# def write_to_file(data: str) -> None:
#     """
#     Функция для записи информации, переданной в нее, в файл
#     """
#     with open('output.txt', 'w') as f:
#         f.write(data)
#
#
# available_functions = {"get_data": get_data, "write_to_file": write_to_file}
#
#
# async def chat():
#     global messages
#     while True:
#         user_input = input("User: ")
#         response = await client.chat(model="qwen3:8b",
#                                      messages=[*messages, {"role": "user", "content": user_input}], stream=True,
#                                      tools=[get_data, write_to_file], think=False)
#         print("AI:", end=" ")
#         buf = ""
#         async for chunk in response:
#             buf += chunk.message.content
#             print(chunk.message.content, end="", flush=True)
#             if chunk.message.tool_calls:
#                 for tool in chunk.message.tool_calls:
#                     # Ensure the function is available, and then call it
#                     if function_to_call := available_functions.get(tool.function.name):
#                         output = function_to_call(**tool.function.arguments)
#                         messages.append(chunk.message)
#                         if output:
#                             messages.append({"role": "tool", "content": str(output), "tool_name": tool.function.name})
#                         final_response = await client.chat(model="qwen3:8b", messages=messages, stream=True,
#                                                            think=False)
#                         async for final_chunk in final_response:
#                             buf += final_chunk.message.content
#                             print(final_chunk.message.content, end="", flush=True)
#                     else:
#                         print('Функция', tool.function.name, 'не найдена')
#         print()
#         messages.extend([{"role": "user", "content": user_input}, {"role": "assistant", "content": buf}])
#


# print(get_data())
