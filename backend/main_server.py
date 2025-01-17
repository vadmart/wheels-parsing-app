import uvicorn
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from requests.utils import set_environ
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi.encoders import jsonable_encoder

from backend.db.models import WheelETRange, WheelRadiusesRange, WheelWidthRange
from db.models import Car, engine, ActualCarActivity
from typing import Annotated

app = FastAPI()

origins = ["http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


def get_session():
    with Session(engine) as s:
        yield s


SessionDep = Annotated[Session, Depends(get_session)]


def serialize_car(ses: Session, c: Car) -> list:
    json_car = jsonable_encoder(c)
    wheel_et_range, wheel_radiuses_range, wheel_width_range = ses.scalar(select(WheelETRange).filter_by(
        wheel_et_range_id=json_car["wheel_et_range_id"])), ses.scalar(select(WheelRadiusesRange).filter_by(
        wheel_radiuses_range_id=json_car["wheel_radiuses_range_id"])), ses.scalar(select(WheelWidthRange).filter_by(
        wheel_width_range_id=json_car["wheel_width_range_id"]
    ))
    del json_car["wheel_et_range_id"], json_car["wheel_radiuses_range_id"], json_car["wheel_width_range_id"]
    json_car["wheel_et_range"] = jsonable_encoder(wheel_et_range)
    del json_car["wheel_et_range"]["wheel_et_range_id"]
    json_car["wheel_radiuses_range"] = jsonable_encoder(wheel_radiuses_range)
    del json_car["wheel_radiuses_range"]["wheel_radiuses_range_id"]
    json_car["wheel_width_range"] = jsonable_encoder(wheel_width_range)
    del json_car["wheel_width_range"]["wheel_width_range_id"]
    return json_car


def serialize_actual_car_activity(ses: Session, aca: ActualCarActivity) -> list:
    json_activity = jsonable_encoder(aca)
    json_activity["car"] = serialize_car(ses, aca.car)
    del json_activity["car_id"]
    return json_activity


@app.get("/cars")
def get_cars(session: SessionDep):
    cars = session.scalars(select(Car)).all()
    response_data = []
    for car in cars:
        car_dict = serialize_car(session, car)
        response_data.append(car_dict)
    return response_data

@app.get("/actual-car-activities")
def get_actual_car_activity(session: SessionDep):
    activities_list = []
    activities = session.scalars(select(ActualCarActivity).join(ActualCarActivity.car)).all()
    for activity in activities:
        activity_dict = serialize_actual_car_activity(session, activity)
        activities_list.append(activity_dict)
    return activities_list


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0")
