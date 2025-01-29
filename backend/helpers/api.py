import backend.config as c
from datetime import datetime

import requests
from requests import Response

from backend.auto_ria.helpers.api import auto_ria_fetch_json_response_data
from backend.type.api_data import SearchedAutoData


def fetch_response_data(url: str, params: dict = None) -> Response | None:
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response
    except requests.exceptions.RequestException as e:
        c.logger.error(f"Network error: {e}")
        return None


def fetch_json_response_data(url: str, params: dict = None) -> dict | None:
    data = fetch_response_data(url, params)
    return data.json() if data else None


def fetch_car_activity(id_: int) -> dict[str, int] | None:
    car_activity_info = fetch_json_response_data(
        f"{c.AUTO_RIA_BASE_API_URL}/auto/used/autos/{id_}/statistic?user_id={c.AUTO_RIA_USER_ID}&api_key={c.AUTO_RIA_API_KEY}")
    return {
        "views_amount": car_activity_info.get("views"),
        "favorites_amount": car_activity_info.get("notepadCount")
    } if car_activity_info else None


def fetch_used_auto_data(auto_id_val: int) -> dict | None:
    auto_info = auto_ria_fetch_json_response_data(
        f"{c.AUTO_RIA_BASE_API_URL}/auto/info?api_key={c.AUTO_RIA_API_KEY}&auto_id={auto_id_val}")
    if not auto_info:
        return
    auto_parameters = auto_info.get("autoData")
    make, model, year, race, announcement_created_at, price, link_to_view = auto_info.get("markNameEng"), auto_info.get(
        "modelNameEng"), \
        auto_parameters.get("year"), auto_parameters.get("raceInt"), datetime.fromisoformat(
        auto_info["addDate"]) if auto_info.get("addDate") else None, auto_info.get(
        "USD"), "https://auto.ria.com" + auto_info.get("linkToView")
    modifications_response = fetch_json_response_data(
        f"{c.WHEEL_SIZE_BASE_API_URL}/modifications/?make={make}&model={model}&year={year}&user_key={c.WHEEL_SIZE_USER_KEY}")
    modifications = modifications_response["data"]
    if len(modifications) > 0:
        slug = modifications[0]["slug"]
        search_by_model_response = fetch_json_response_data(
            f"{c.WHEEL_SIZE_BASE_API_URL}/search/by_model/?make={make}&model={model}&year={year}&modification={slug}&user_key={c.WHEEL_SIZE_USER_KEY}")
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
            return {"car_id": auto_id_val,
                    "price": price,
                    "is_new": False,
                    "make": make,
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
                    "race_int": race,
                    "announcement_created_at": announcement_created_at,
                    "car_page_url": link_to_view}
        else:
            c.logger.warning(
                f"Wheel-Size: There are no disks for: id: {auto_id_val} vendor: {make}, model: {model}, year: {year}")
    else:
        c.logger.warning(
            f"Wheel-Size: There are no modifications for: id: {auto_id_val} vendor: {make}, model: {model}, year: {year}")
    return {
        "car_id": auto_id_val,
        "price": price,
        "is_new": False,
        "make": make,
        "model": model,
        "year": year,
        "wheels_data": {},
        "race_int": race,
        "announcement_created_at": announcement_created_at,
        "car_page_url": link_to_view
    }


def fetch_new_auto_data():
    # TODO: implement parsing new auto data
    pass


def fetch_auto_data(searched_auto_data: SearchedAutoData):
    auto_id, is_new = int(searched_auto_data["id"]), searched_auto_data["type"]
    is_new = False if searched_auto_data["type"] == "UsedAuto" else True
    if not is_new:
        return fetch_used_auto_data(auto_id)
