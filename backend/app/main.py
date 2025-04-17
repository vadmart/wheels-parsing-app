import asyncio
import json
from logging import INFO

from backend.app import config as c
from fastapi.responses import JSONResponse, StreamingResponse
import backend.src.helpers.redis.api as redis_api

import backend.app.parser as parser
import uvicorn
from fastapi import FastAPI, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.src.db import engine
from backend.src.db.session import get_session
from backend.src.db.models import Car, ActualCarActivity, CarsModels
from typing import Annotated
from backend.src.helpers.utils import serialize_car, serialize_actual_car_activity
from backend.src.auto_ria.services.remaining_requests_counter import \
    RemainingRequestsCounterSingleton as CounterSingleton, logger
from backend.src.type.parser_data import ParserData

app = FastAPI()

origins = [c.ORIGIN]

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



@app.post("/start-parsing")
async def start_parsing(parser_data: list[ParserData],
                        background_tasks: BackgroundTasks):
    # logger.info(f"Parser data :>> {parser_data}")
    for i, parser_data_piece in enumerate(parser_data):
        with Session(engine) as session:
            print(f"Created session: %s", session)
            # background_tasks.add_task(parser.start_parser,
            #                           ses=session,
            #                           car_brand_id=parser_data_piece.brand_id,
            #                           car_model_id=parser_data_piece.model_id,
            #                           start_page=parser_data_piece.start_page,
            #                           end_page=parser_data_piece.end_page)
    return JSONResponse(content={"data": "The parsing was started!"}, background=background_tasks)


async def remaining_requests_generator():
    counter = CounterSingleton.get_instance()
    buf_data = {"remaining_reqs_amount": counter.remaining_reqs_amount}
    yield f"data: {json.dumps(buf_data)}\n\n"
    while True:
        if counter.remaining_reqs_amount != buf_data["remaining_reqs_amount"]:
            buf_data["remaining_reqs_amount"] = counter.remaining_reqs_amount
            yield f"data: {json.dumps(buf_data)}\n\n"
        await asyncio.sleep(0)


@app.get("/check-remaining-requests")
async def check_remaining_requests():
    return StreamingResponse(remaining_requests_generator(), media_type="text/event-stream")


@app.get("/cars/brands-and-models")
async def cars_brands_and_models(session: SessionDep):
    return session.scalars(select(CarsModels)).first().data


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", log_config=c.LOGGING_CONFIG)
