from sqlalchemy.orm import Session

from backend.src.db.models import WheelWidthRange, WheelETRange, WheelRadiusesRange, Car
from backend.src.type.api_data import CarData


def create_auto_with_wheels(ses: Session, data: CarData):
    wheels_data = data.get("wheels_data")
    wheels_data_ids = {"wheel_radiuses_range_id": None,
                       "wheel_et_range_id": None,
                       "wheel_width_range_id": None,
                       "wheel_pcd": None}
    if wheels_data:
        wwr = WheelWidthRange.get_or_create(ses, wheel_min_width=wheels_data["min_width"],
                                            wheel_max_width=wheels_data["max_width"])
        wetr = WheelETRange.get_or_create(ses, wheel_min_et=wheels_data["min_et"], wheel_max_et=wheels_data["max_et"])
        wrr = WheelRadiusesRange.get_or_create(ses, wheel_min_radius=wheels_data["min_radius"],
                                               wheel_max_radius=wheels_data["max_radius"])
        wheels_data_ids["wheel_radiuses_range_id"] = wrr.wheel_radiuses_range_id
        wheels_data_ids["wheel_et_range_id"] = wetr.wheel_et_range_id
        wheels_data_ids["wheel_width_range_id"] = wwr.wheel_width_range_id
        wheels_data_ids["wheel_pcd"] = wheels_data["pcd"]
    c = Car.get_or_create(session=ses, car_id=data["car_id"], car_brand=data["make"], car_model=data["model"],
            year_of_issue=data["year"], is_new=data["is_new"],
            wheel_pcd=wheels_data_ids["wheel_pcd"],
            race=data.get("race_int"),
            announcement_created_at=data["announcement_created_at"],
            wheel_radiuses_range_id=wheels_data_ids["wheel_radiuses_range_id"],
                          wheel_et_range_id=wheels_data_ids["wheel_et_range_id"],
                          wheel_width_range_id=wheels_data_ids["wheel_width_range_id"],
                          car_page_url=data["car_page_url"]
            )
    return c
