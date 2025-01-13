from sqlalchemy import select
from sqlalchemy.orm import Session
from backend.models import WheelRadiusesRange, engine



def test_car_insert_and_select():
    with Session(engine) as session:
        wrr = WheelRadiusesRange(wheel_min_radius=14, wheel_max_radius=20)
        session.add(wrr)
        session.commit()
        obj = select(WheelRadiusesRange).where(WheelRadiusesRange.wheel_radiuses_range_id == wrr.wheel_radiuses_range_id)
        radiuses_range = session.scalar(obj)
        print(radiuses_range)

if __name__ == "__main__":
    test_car_insert_and_select()
