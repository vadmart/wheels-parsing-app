import json

from celery.result import AsyncResult
from redis.asyncio import Redis
from fastapi.params import Depends

from backend.src import config as c
from backend.src.statistics import get_average_views
from backend.src.tasks import parser
from fastapi.responses import JSONResponse, StreamingResponse

import uvicorn
from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import func

from backend.src.config import async_redis_client
from backend.src.db.database import SessionDep
from backend.src.db.new_models import Car, Announcement, ActualCarActivity, WheelRadiiRange, WheelETsRange
from backend.src.auto_ria.services.remaining_requests_counter import \
    logger
from backend.src.type.parser_data import ParserData
from backend.src.db import new_models
from sqlmodel import select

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


@app.get("/check-remaining-requests")
async def check_remaining_requests(redis: Redis = Depends(async_redis_client)):
    return StreamingResponse(listen_to_channel(redis), media_type="text/event-stream")


@app.get("/v2/cars/")
async def get_cars(session: new_models.SessionDep):
    cars = session.exec(select(new_models.ActualCarActivity).join(new_models.Announcement).join(new_models.Car)).all()
    return cars

@app.get("/v2/create-supply-plan")
async def create_supply_plan(session: new_models.SessionDep):
    cars = get_average_views(session=session)
    return cars

# @app.get("/v1/actual-car-activities")
# async def get_actual_car_activity(session: SessionDep):
#     activities_list = []
#     activities = session.scalars(select(ActualCarActivity)).all()
#     for activity in activities:
#         activity_dict = serialize_actual_car_activity(session, activity)
#         activities_list.append(activity_dict)
#     return activities_list


@app.get("/v2/actual-car-activities", response_model=list[new_models.ActualCarActivityPublic])
async def get_actual_car_activity(session: new_models.SessionDep):
    statement = select(new_models.ActualCarActivity)
    activities = session.scalars(statement).all()
    return activities


@app.get("/v2/cars/brands-and-models", response_model=list[new_models.CarBrandAUTORIAPublic])
async def cars_brands_and_models(session: new_models.SessionDep):
    return session.exec(select(new_models.CarBrand)).all()


# @app.get("/cars/brands-and-models")
# async def cars_brands_and_models(session: SessionDep):
#     return session.scalars(select(CarsModels)).first().data


@app.post("/start-parsing")
async def start_parsing(parser_data: list[ParserData],
                        background_tasks: BackgroundTasks):
    logger.info(f"Start parsing with data : {parser_data}")
    tasks = []
    for i, parser_data_piece in enumerate(parser_data):
        task = parser.start_parser.apply_async(kwargs=dict(selected_car_brand_id=parser_data_piece.brand_id,
                                                           selected_car_model_id=parser_data_piece.model_id,
                                                           start_page=parser_data_piece.start_page,
                                                           end_page=parser_data_piece.end_page))
        tasks.append({"task_id": task.id, "task_status": task.status, **dict(parser_data_piece)})
    return JSONResponse(content={"data": tasks}, background=background_tasks)


@app.post("/tasks/{task_id}/stop", status_code=204)
def stop_task(task_id: str):
    result = AsyncResult(task_id)
    result.revoke(terminate=True, signal="SIGTERM")


@app.get("/statistics/average-views")
def statistics(session: SessionDep):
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
def announcements_amount(session: SessionDep):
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
