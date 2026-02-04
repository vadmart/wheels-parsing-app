import io
import json
import logging

from ollama import AsyncClient, Message

from backend.src import ai_reporter
from celery.result import AsyncResult
from redis.asyncio import Redis
from fastapi.params import Depends

import backend.src.db.public_models
from backend.src import config as c
from backend.src.ai_reporter import LLMParserAsyncClient
from backend.src.db.methods import get_actual_car_activities
from backend.src.tasks import parser
from fastapi.responses import JSONResponse, StreamingResponse, FileResponse

import uvicorn
from fastapi import FastAPI, BackgroundTasks, Body, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.src.config import async_redis_client
from backend.src.db.database import SessionDep
from backend.src.db.new_models import Car, Announcement, ActualCarActivity, WheelRadiiRange, WheelETsRange
from backend.src.type.parser_data import ParserData
from backend.src.db import new_models
from sqlmodel import select, func

logger = logging.getLogger(__name__)
app = FastAPI()

origins = [c.ORIGIN]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

async def listen_to_channel(redis: Redis):
    async with redis.pubsub() as listener:
        await listener.subscribe("sse:general")
        while True:
            message = await listener.get_message()
            if message is None:
                continue
            if message.get("type") == "message":
                message = json.loads(message["data"])
                yield f"event: createActivity\ndata: {json.dumps(message)}\n\n"


@app.get("/sse")
async def sse(redis: Redis = Depends(async_redis_client)):
    return StreamingResponse(listen_to_channel(redis), media_type="text/event-stream")


@app.get("/v2/cars/")
async def get_cars(session: new_models.SessionDep):
    cars = session.exec(select(new_models.ActualCarActivity).join(new_models.Announcement).join(new_models.Car)).all()
    return cars


@app.post("/v2/ai-reporter/chat")
async def ai_reporter_chat(messages: list[Message]):
    client = ai_reporter.LLMParserAsyncClient()
    return StreamingResponse(client.chat(messages=messages))


@app.get("/v2/actual-car-activities", response_model=list[backend.src.db.public_models.ActualCarActivityPublic])
async def get_actual_car_activity(session: new_models.SessionDep):
    return get_actual_car_activities(session=session)


@app.get("/v2/cars/brands-and-models", response_model=list[backend.src.db.public_models.CarBrandAUTORIAPublic])
async def cars_brands_and_models(session: new_models.SessionDep):
    return session.exec(select(new_models.CarBrand)).all()


@app.post("/start-parsing")
async def start_parsing(parser_data: list[ParserData],
                        background_tasks: BackgroundTasks):
    logger.info(f"Start parsing with data : {parser_data}")
    tasks = []
    for i, parser_data_piece in enumerate(parser_data):
        task = parser.start_parser.apply_async(kwargs=dict(selected_car_brand_id=parser_data_piece.brand_id,
                                                           selected_car_model_id=parser_data_piece.model_id,
                                                           duration=parser_data_piece.duration,
                                                           start_page=parser_data_piece.start_page,
                                                           end_page=parser_data_piece.end_page))
        tasks.append({"task_id": task.id, "task_status": task.status, **dict(parser_data_piece)})
    return JSONResponse(content={"data": tasks}, background=background_tasks)


@app.post("/tasks/{task_id}/stop", status_code=204)
def stop_task(task_id: str):
    result = AsyncResult(task_id)
    result.revoke(terminate=True, signal="SIGTERM")


@app.post("/v2/connect-to-ollama")
async def connect_to_ollama(ollama_address: str = Body(..., embed=True)) -> list[str]:
    """
    Establishes connect to Ollama and returns a list of available models
    Params: ollama_address: str – Address to connect to an Ollama server
    Returns:
        List of available models
    """
    try:
        # Create a temporary async client (do NOT use the singleton client here,
        # because the singleton caches the instance per class and would ignore a new host)
        client = LLMParserAsyncClient(host=ollama_address, timeout=5)

        # The Ollama Python SDK provides `list()` to retrieve local models.
        # It returns a dict like {"models": [{"name": "model1", ...}, ...]}
        models_response = await client.list()
        models = models_response.get("models", [])
        model_names = [model.model for model in models]

        return model_names
    except Exception as exc:
        # Log the error (if a logger is configured) and return a 502 Bad Gateway
        # indicating that the Ollama server could not be reached or responded incorrectly.
        raise HTTPException(
            status_code=502,
            detail=f"Failed to connect to Ollama at {ollama_address}: {str(exc)}"
        )


@app.get("/statistics/average-views")
async def statistics(session: SessionDep):
    response_data = []
    auto_data_with_average_views = \
        (session.query(Car.wheel_pcd,
                       WheelRadiiRange.wheel_min_radius,
                       WheelRadiiRange.wheel_max_radius,
                       WheelETsRange.wheel_min_et,
                       WheelETsRange.wheel_max_et,
                       func.round(func.avg(ActualCarActivity.views_amount)).label("average_views"),
                       func.round(func.max(ActualCarActivity.views_amount)).label("max_views"))
         .join(ActualCarActivity.announcement)
         .join(Announcement.car)
         .join(Car.wheel_radii_range)
         .join(Car.wheel_ets_range)
         .group_by(ActualCarActivity.announcement,
                   Announcement.car,
                   Car.wheel_pcd,
                   WheelRadiiRange.wheel_min_radius,
                   WheelRadiiRange.wheel_max_radius,
                   WheelETsRange.wheel_min_et,
                   WheelETsRange.wheel_max_et))
    for row in auto_data_with_average_views:
        response_data.append(row._asdict())
    response_data.sort(key=lambda x: x["average_views"], reverse=True)
    return response_data


@app.get("/statistics/announcements-amount")
async def announcements_amount(session: SessionDep):
    response_data = []
    announcements_amount_query = session.query(Car.car_brand, Car.is_new,
                                               func.count(Car.car_id).label("announcements_amount")).group_by(
        Car.car_brand, Car.is_new)
    for row in announcements_amount_query:
        row_dict = row._asdict()
        row_dict["is_new"] = str(row_dict["is_new"])
        response_data.append(row_dict)
    response_data.sort(key=lambda x: x["car_brand"])
    return response_data


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", log_config=c.LOGGING_CONFIG)
