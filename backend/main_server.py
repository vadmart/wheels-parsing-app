import asyncio
import json

from fastapi.responses import JSONResponse, StreamingResponse
import backend.helpers.redis.api as redis_api

import backend.main_parser as parser
import uvicorn
from fastapi import FastAPI, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session
from backend.db.session import get_session
from db.models import Car, ActualCarActivity
from typing import Annotated
import backend.config as config
from backend.helpers.utils import serialize_car, serialize_actual_car_activity
from backend.auto_ria.services.remaining_requests_counter import RemainingRequestsCounterSingleton as CounterSingleton

app = FastAPI()

origins = ["http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

SessionDep = Annotated[Session, Depends(get_session)]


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


@app.get("/start-parsing")
async def start_parsing(session: SessionDep, background_task: BackgroundTasks, brand: str, model: str = None):
    car_brand_id = config.MARKS_AND_IDS.get(brand)
    if car_brand_id:
        background_task.add_task(parser.start_parser, ses=session, car_brand_id=car_brand_id)
        return JSONResponse(content={"detail": "The parsing was started!"}, status_code=202)
    else:
        return JSONResponse(content={"detail": "This car does not exist!"}, status_code=400)


async def remaining_requests_generator():
    counter = CounterSingleton.get_instance()
    buf_data = {"remaining_reqs_amount": counter.remaining_reqs_amount, "timestamp": str(counter.timestamp)}
    yield f"data: {json.dumps(buf_data)}\n\n"
    while True:
        if counter.remaining_reqs_amount != buf_data["remaining_reqs_amount"]:
            buf_data["remaining_reqs_amount"], buf_data["timestamp"] = counter.remaining_reqs_amount, str(counter.timestamp)
            yield f"data: {json.dumps(buf_data)}\n\n"
        await asyncio.sleep(0.1)


@app.get("/check-remaining-requests")
async def check_remaining_requests():
    return StreamingResponse(remaining_requests_generator(), media_type="text/event-stream")

@app.get("/cars/brands-and-models")
async def cars_brands_and_models():
    return redis_api.get_cars()


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0")
