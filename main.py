from datetime import datetime

import psycopg
import logging
import requests
from psycopg import Cursor

from models import Car, ActualCarActivity, WheelETRange, WheelRadiusesRange, WheelWidthRange

logging.basicConfig(filename="wheels.log", encoding="UTF-8", level=logging.WARNING)
logger = logging.getLogger(__name__)

AUTO_RIA_API_KEY = "foj0d21PAC79BOfiKTB7lBPpQlHIrXDULODSjVbI"
AUTO_RIA_USER_ID = "10765983"
WHEEL_SIZE_USER_KEY = "b59a3406bb89fae7b601cfff0c28474b"


def get_used_auto_data(auto_id_val: int):
    auto_info = requests.get(
        f"https://developers.ria.com/auto/info?api_key={AUTO_RIA_API_KEY}&auto_id={auto_id_val}").json()
    make, model, year, race, announcement_created_at = auto_info.get("markNameEng"), auto_info.get("modelNameEng"), \
        auto_info["autoData"].get("year"), auto_info["autoData"].get("raceInt"), datetime.fromisoformat(
        auto_info["addDate"])
    modifications_response = requests.get(
        f"https://api.wheel-size.com/v2/modifications/?make={make}&model={model}&year={year}&user_key={WHEEL_SIZE_USER_KEY}")
    modifications = modifications_response.json()["data"]
    if len(modifications) > 0:
        slug = modifications[0]["slug"]
        search_by_model_response = requests.get(
            f"https://api.wheel-size.com/v2/search/by_model/?make={make}&model={model}&year={year}&modification={slug}&user_key={WHEEL_SIZE_USER_KEY}")
        search_by_model = search_by_model_response.json()["data"]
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
                    "race": race,
                    "announcement_created_at": announcement_created_at}
        else:
            logger.warning(
                f"Wheel-Size: There are no disks for: id: {auto_id_val} vendor: {make}, model: {model}, year: {year}")
    else:
        logger.warning(
            f"Wheel-Size: There are no modifications for: id: {auto_id_val} vendor: {make}, model: {model}, year: {year}")


def get_new_auto_data():
    pass


def add_wheel_info_to_db(cursor: Cursor, wheels_data):
    # wheel_radiuses_range_id = cursor.execute(
    #     f"""SELECT WHEEL_RADIUSES_RANGE_ID FROM WHEEL_RADIUSES_RANGE WHERE WHEEL_MIN_RADIUS={wheels_data["min_radius"]}
    #                     AND WHEEL_MAX_RADIUS={wheels_data["max_radius"]}""").fetchone()
    # if not wheel_radiuses_range_id:
    #     cursor.execute(
    #         f"""INSERT INTO WHEEL_RADIUSES_RANGE(WHEEL_MIN_RADIUS, WHEEL_MAX_RADIUS) VALUES ({wheels_data["min_radius"]}, {wheels_data["max_radius"]})""")
    #     wheel_radiuses_range_id = cursor.execute(
    #         f"""SELECT WHEEL_RADIUSES_RANGE_ID FROM WHEEL_RADIUSES_RANGE WHERE WHEEL_MIN_RADIUS={wheels_data["min_radius"]}
    #                         AND WHEEL_MAX_RADIUS={wheels_data["max_radius"]}""").fetchone()
    # wheel_radiuses_range_id = wheel_radiuses_range_id[0]
    #
    # wheel_et_range_id = cursor.execute(
    #     f"""SELECT WHEEL_ET_RANGE_ID FROM WHEEL_ET_RANGE WHERE WHEEL_MIN_ET={wheels_data["min_et"]}
    #                     AND WHEEL_MAX_ET={wheels_data["max_et"]}""").fetchone()
    # if not wheel_et_range_id:
    #     cursor.execute(f"""INSERT INTO WHEEL_ET_RANGE(WHEEL_MIN_ET, WHEEL_MAX_ET) VALUES ({wheels_data["min_et"]},
    #                     {wheels_data["max_et"]})""")
    #     wheel_et_range_id = cursor.execute(
    #         f"""SELECT WHEEL_ET_RANGE_ID FROM WHEEL_ET_RANGE WHERE WHEEL_MIN_ET={wheels_data["min_et"]}
    #                         AND WHEEL_MAX_ET={wheels_data["max_et"]}""").fetchone()
    # wheel_et_range_id = wheel_et_range_id[0]
    #
    # wheel_width_range_id = cursor.execute(
    #     f"""SELECT WHEEL_WIDTH_RANGE_ID FROM WHEEL_WIDTH_RANGE WHERE WHEEL_MIN_WIDTH={wheels_data["min_width"]}
    #                     AND WHEEL_MAX_WIDTH={wheels_data["max_width"]}""").fetchone()
    # if not wheel_width_range_id:
    #     cursor.execute(
    #         f"""INSERT INTO WHEEL_WIDTH_RANGE(WHEEL_MIN_WIDTH, WHEEL_MAX_WIDTH) VALUES ({wheels_data["min_width"]}, {wheels_data["max_width"]})""")
    #     wheel_width_range_id = cursor.execute(
    #         f"""SELECT WHEEL_WIDTH_RANGE_ID FROM WHEEL_WIDTH_RANGE WHERE WHEEL_MIN_WIDTH={wheels_data["min_width"]} AND WHEEL_MAX_WIDTH={wheels_data["max_width"]}""").fetchone()
    # wheel_width_range_id = wheel_width_range_id[0]
    wwr = WheelWidthRange(wheel_min_width=wheels_data["min_width"], wheel_max_width=wheels_data["max_width"])
    wwr.save(cursor)
    wetr = WheelETRange(wheel_min_et=wheels_data["min_et"], wheel_max_et=wheels_data["max_et"])
    wetr.save(cursor)
    wrr = WheelRadiusesRange(wheel_min_radius=wheels_data["min_radius"], wheel_max_radius=wheels_data["max_radius"])
    wrr.save(cursor)
    return {
        "wheel_radiuses_range_id": wrr.id_,
        "wheel_et_range_id": wetr.id_,
        "wheel_width_range_id": wwr.id_
    }


def get_car_activity(id_: int):
    car_activity_info = requests.get(
        f"https://developers.ria.com/auto/used/autos/{id_}/statistic?user_id={AUTO_RIA_USER_ID}&api_key={AUTO_RIA_API_KEY}").json()
    if not car_activity_info.get("views"):
        raise Exception(car_activity_info)
    return {
        "views_amount": car_activity_info["views"],
        "favorites_amount": car_activity_info["notepad_count"]
    }


searched_auto = requests.get(f"https://developers.ria.com/auto/search/?api_key={AUTO_RIA_API_KEY}")

# Connect to an existing database
with psycopg.connect("dbname=wheels user=postgres password=F3ckMW0T3spuJjFwh78L host=192.168.1.163 port=8010") as conn:
    # Open a cursor to perform database operations
    with conn.cursor() as cur:
        if searched_auto.status_code == 200:
            searched_data = searched_auto.json()
            for searched_auto_data in searched_data["result"]["search_result_common"]["data"]:
                auto_id, auto_type = searched_auto_data["id"], searched_auto_data["type"]
                if cur.execute("SELECT CAR_ID FROM CAR WHERE CAR_ID = %s", (auto_id,)).fetchone():
                    continue
                is_new = False if searched_auto_data["type"] == "UsedAuto" else True
                if is_new:
                    continue
                else:
                    auto_data = get_used_auto_data(auto_id)
                if not auto_data:
                    continue
                wheel_data_in_db = add_wheel_info_to_db(cur, auto_data["wheels_data"])
                c = Car(id_=auto_id, make=auto_data["make"], model=auto_data["model"],
                        year=auto_data["year"], is_new=is_new,
                        wheel_radiuses_range_id=wheel_data_in_db["wheel_radiuses_range_id"],
                        wheel_et_range_id=wheel_data_in_db["wheel_et_range_id"],
                        wheel_pcd=auto_data["wheels_data"]["pcd"],
                        wheel_width_range_id=wheel_data_in_db["wheel_width_range_id"], race=auto_data["raceInt"])
                c.save(cur)
                car_activity = get_car_activity(id_=auto_id)
                actual_car_activity = ActualCarActivity(car_id=auto_id, fact_created_at=datetime.now(),
                                                        announcement_created_at=auto_data["announcement_created_at"],
                                                        views_amount=car_activity["views_amount"],
                                                        favorites_amount=car_activity["favorites_amount"])
                actual_car_activity.save(cur)
                conn.commit()
