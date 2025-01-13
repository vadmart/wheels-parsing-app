from datetime import datetime

from sqlalchemy import select

from backend.helpers import fetch_json_response_data
from sqlalchemy.orm import Session

from models import Car, ActualCarActivity, WheelETRange, WheelRadiusesRange, WheelWidthRange, engine
from backend.config import logger, AUTO_RIA_API_KEY, AUTO_RIA_USER_ID, WHEEL_SIZE_USER_KEY


def get_used_auto_data(auto_id_val: int):
    logger.info(f"Get data for auto {auto_id_val}")
    auto_info = fetch_json_response_data(
        f"https://developers.ria.com/auto/info?api_key={AUTO_RIA_API_KEY}&auto_id={auto_id_val}")
    if not auto_info:
        return
    auto_parameters = auto_info.get("autoData")
    make, model, year, race, announcement_created_at = auto_info.get("markNameEng"), auto_info.get("modelNameEng"), \
        auto_parameters.get("year"), auto_parameters.get("raceInt"), datetime.fromisoformat(
        auto_info["addDate"]) if auto_info.get("addDate") else None
    modifications_response = fetch_json_response_data(
        f"https://api.wheel-size.com/v2/modifications/?make={make}&model={model}&year={year}&user_key={WHEEL_SIZE_USER_KEY}")
    modifications = modifications_response["data"]
    if len(modifications) > 0:
        slug = modifications[0]["slug"]
        search_by_model_response = fetch_json_response_data(
            f"https://api.wheel-size.com/v2/search/by_model/?make={make}&model={model}&year={year}&modification={slug}&user_key={WHEEL_SIZE_USER_KEY}")
        search_by_model = search_by_model_response["data"]
        if len(search_by_model) > 0:
            auto_wheels_data = search_by_model[0]
            wheel_pcd = auto_wheels_data["technical"]["bolt_pattern"]
            wheels = auto_wheels_data["wheels"]
            radiuses, ets, widths = [], [], []
            for wheel in wheels:
                front = wheel["front"]
                if rim_diameter := front["rim_diameter"]:
                    radiuses.append(rim_diameter)
                if rim_offset := front["rim_offset"]:
                    ets.append(rim_offset)
                if rim_width := front["rim_width"]:
                    widths.append(rim_width)
                rear = wheel["rear"]
                if rim_diameter := rear["rim_diameter"]:
                    radiuses.append(rim_diameter)
                if rim_offset := rear["rim_offset"]:
                    ets.append(rim_offset)
                if rim_width := rear["rim_width"]:
                    widths.append(rim_width)
            min_radius, max_radius = min(radiuses), max(radiuses)
            min_et, max_et = min(ets), max(ets)
            min_width, max_width = min(widths), max(widths)
            return {"make": make,
                    "model": model,
                    "year": year,
                    "wheels_data": {
                        "min_radius": min_radius,
                        "max_radius": max_radius,
                        "min_et": min_et,
                        "max_et": max_et,
                        "min_width": min_width,
                        "max_width": max_width,
                        "pcd": wheel_pcd
                    },
                    "raceInt": race,
                    "announcement_created_at": announcement_created_at}
        else:
            logger.warning(
                f"Wheel-Size: There are no disks for: id: {auto_id_val} vendor: {make}, model: {model}, year: {year}")
    else:
        logger.warning(
            f"Wheel-Size: There are no modifications for: id: {auto_id_val} vendor: {make}, model: {model}, year: {year}")


def get_new_auto_data():
    pass


def get_car_activity(id_: int) -> dict[str, int]:
    car_activity_info = fetch_json_response_data(
        f"https://developers.ria.com/auto/used/autos/{id_}/statistic?user_id={AUTO_RIA_USER_ID}&api_key={AUTO_RIA_API_KEY}")
    return {
        "views_amount": car_activity_info.get("views"),
        "favorites_amount": car_activity_info.get("notepadCount")
    } if car_activity_info else None


def parse_auto_data(start_page: int = 1, end_page: int = 1, count: int = 10):
    with Session(engine) as session:
        for page in range(start_page, end_page + 1):
            searched_auto = fetch_json_response_data(f"https://developers.ria.com/auto/search/?api_key={AUTO_RIA_API_KEY}&page={page}&count={count}")
            if searched_auto:
                # Connect to an existing database
                for searched_auto_data in searched_auto["result"]["search_result_common"]["data"]:
                    auto_id, auto_type = int(searched_auto_data["id"]), searched_auto_data["type"]
                    car_from_db = select(Car).where(Car.car_id == auto_id)
                    if session.scalar(car_from_db):
                        continue
                    is_new = False if searched_auto_data["type"] == "UsedAuto" else True
                    if is_new:
                        continue # TODO: need to add handling of new auto (if it makes sense, if not, just ignore new auto)
                    else:
                        auto_data = get_used_auto_data(auto_id)
                    if not auto_data:
                        continue
                    wheels_data = auto_data["wheels_data"]
                    wwr = WheelWidthRange.get_or_create(session, wheel_min_width=wheels_data["min_width"],
                                                  wheel_max_width=wheels_data["max_width"])
                    wetr = WheelETRange.get_or_create(session, wheel_min_et=wheels_data["min_et"], wheel_max_et=wheels_data["max_et"])
                    wrr = WheelRadiusesRange.get_or_create(session, wheel_min_radius=wheels_data["min_radius"],
                                             wheel_max_radius=wheels_data["max_radius"])
                    c = Car(car_id=auto_id, car_brand=auto_data["make"], car_model=auto_data["model"],
                            year_of_issue=auto_data["year"], is_new=is_new,
                            wheel_radiuses_range_id=wrr.wheel_radiuses_range_id,
                            wheel_et_range_id=wetr.wheel_et_range_id,
                            wheel_pcd=wheels_data["pcd"],
                            wheel_width_range_id=wwr.wheel_width_range_id, race=auto_data.get("raceInt"))
                    session.add(c)
                    session.commit()
                    car_activity = get_car_activity(id_=auto_id)
                    if not car_activity:
                        continue
                    actual_car_activity = ActualCarActivity(car_id=auto_id,
                                                            announcement_created_at=auto_data["announcement_created_at"],
                                                            views_amount=car_activity["views_amount"],
                                                            favorites_amount=car_activity.get("favorites_amount"))
                    session.add(actual_car_activity)
                    session.commit()

if __name__ == "__main__":
    try:
        parse_auto_data(start_page=2, end_page=3)
    except Exception as e:
        logger.error(e, exc_info=True)
