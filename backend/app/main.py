import asyncio
import json
from threading import Lock

from celery.result import AsyncResult
from redis.asyncio import Redis
from celery.signals import task_success
from fastapi.params import Depends
from queue import Queue
from starlette.requests import Request

from backend.app import config as c, parser
from fastapi.responses import JSONResponse, StreamingResponse

import uvicorn
from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select

from backend.app.config import async_redis_client, redis_client
from backend.src.db.database import SessionDep
from backend.src.db.models import Car, ActualCarActivity, CarsModels
from backend.src.helpers.utils import serialize_car, serialize_actual_car_activity
from backend.src.auto_ria.services.remaining_requests_counter import \
    RemainingRequestsCounterSingleton as CounterSingleton, logger
from backend.src.type.parser_data import ParserData

app = FastAPI()
# Thread-safe queue for SSE data
sse_queue = Queue()
sse_lock = Lock()

origins = [c.ORIGIN]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/cars")
async def get_cars(session: SessionDep):
    cars = session.scalars(select(Car)).all()
    response_data = []
    for car in cars:
        car_dict = serialize_car(session, car)
        response_data.append(car_dict)
    return response_data


@app.get("/actual-car-activities")
async def get_actual_car_activity(session: SessionDep):
    activities_list = []
    activities = session.scalars(select(ActualCarActivity).join(ActualCarActivity.car)).all()
    for activity in activities:
        activity_dict = serialize_actual_car_activity(session, activity)
        activities_list.append(activity_dict)
    return activities_list


@app.post("/start-parsing")
async def start_parsing(parser_data: list[ParserData],
                        background_tasks: BackgroundTasks):
    logger.info(f"Start parsing with data : {parser_data}")
    tasks = []
    for i, parser_data_piece in enumerate(parser_data):
        task = parser.start_parser.apply_async(kwargs=dict(car_brand_id=parser_data_piece.brand_id,
                                                           car_model_id=parser_data_piece.model_id,
                                                           start_page=parser_data_piece.start_page,
                                                           end_page=parser_data_piece.end_page))
        tasks.append({"task_id": task.id, "task_status": task.status, **dict(parser_data_piece)})
    return JSONResponse(content={"data": tasks}, background=background_tasks)


async def listen_to_channel(redis: Redis):
    async with redis.pubsub() as listener:
        await listener.subscribe("sse:general")
        while True:
            message = await listener.get_message()
            if message is None:
                continue
            if message.get("type") == "message":
                message = json.loads(message["data"])
                yield f"event: onChangeTaskState\ndata: {json.dumps(message)}\n\n"

@task_success.connect
def task_sent_handler(sender=None, result=None, **kwargs):
    # information about task are located in headers for task messages
    # using the task protocol version 2.
    if sender:  # Check that sender exists
        task_id = sender.request.id
        task = AsyncResult(task_id)
        redis = redis_client()
        with redis.pubsub() as listener:
            listener.subscribe("sse:general")
            message = {"task_id": task_id, "task_status": task.status}
            redis.publish("sse:general", json.dumps(message))


@app.get("/check-remaining-requests")
async def check_remaining_requests(request: Request, redis: Redis = Depends(async_redis_client)):
    # def get_message():
    #     counter = CounterSingleton.get_instance()
    #     buf_data = {"remaining_reqs_amount": counter.remaining_reqs_amount}
    #     yield f"data: {json.dumps(buf_data)}\n\n"
    return StreamingResponse(listen_to_channel(redis), media_type="text/event-stream")

@app.get("/cars/brands-and-models")
async def cars_brands_and_models(session: SessionDep):
    return session.scalars(select(CarsModels)).first().data


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", log_config=c.LOGGING_CONFIG)
