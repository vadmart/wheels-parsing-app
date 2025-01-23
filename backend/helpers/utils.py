from fastapi.encoders import jsonable_encoder
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.db.models import Car, WheelETRange, WheelRadiusesRange, WheelWidthRange, ActualCarActivity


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