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


@app.get("/cars")
def get_cars(session: SessionDep):
    cars = session.scalars(select(Car)).all()
    response_data = []
    for car in cars:
        json_car = jsonable_encoder(car)
        wheel_et_range, wheel_radiuses_range, wheel_width_range = session.scalar(select(WheelETRange).filter_by(
            wheel_et_range_id=json_car["wheel_et_range_id"])), session.scalar(select(WheelRadiusesRange).filter_by(
            wheel_radiuses_range_id=json_car["wheel_radiuses_range_id"])), session.scalar(select(WheelWidthRange).filter_by(
            wheel_width_range_id=json_car["wheel_width_range_id"]
        ))
        del json_car["wheel_et_range_id"], json_car["wheel_radiuses_range_id"], json_car["wheel_width_range_id"]
        json_car["wheel_et_range"] = jsonable_encoder(wheel_et_range)
        del json_car["wheel_et_range"]["wheel_et_range_id"]
        json_car["wheel_radiuses_range"] = jsonable_encoder(wheel_radiuses_range)
        del json_car["wheel_radiuses_range"]["wheel_radiuses_range_id"]
        json_car["wheel_width_range"] = jsonable_encoder(wheel_width_range)
        del json_car["wheel_width_range"]["wheel_width_range_id"]
        response_data.append(json_car)
    return response_data

@app.get("/actual-car-activities")
def get_actual_car_activity(session: SessionDep):
    activities_list = []
    activities = session.scalars(select(ActualCarActivity).join(ActualCarActivity.car)).all()
    for activity in activities:
        activity_dict = jsonable_encoder(activity)
        activity_dict["car"] = jsonable_encoder(activity.car)
        del activity_dict["car_id"]
        activities_list.append(activity_dict)
    return activities_list

@app.get("/announcement-summary")
def announcement_summary(session: SessionDep):
    aca = session.scalars(select(ActualCarActivity))


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0")
