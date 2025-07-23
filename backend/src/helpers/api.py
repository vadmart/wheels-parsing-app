from typing_extensions import Any

import backend.src.config as c
import logging
from datetime import datetime

import requests
from requests import Response

from backend.src.auto_ria.helpers.api import auto_ria_fetch_json_response_data
from backend.src.auto_ria.types.api import SearchResultCommonDataDict
from backend.src.type.api_data import SearchedAutoData, CarData, WheelsData

logger = logging.getLogger(__name__)


def fetch_response_data(url: str, params: dict = None) -> Response | None:
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response
    except requests.exceptions.RequestException as e:
        logger.error(f"Network error: {e}")
        return None


def fetch_json_response_data(url: str, params: dict = None) -> dict | None:
    data = fetch_response_data(url, params)
    return data.json() if data else None

def fetch_plain_text_response_data(url: str, params: dict = None) -> str | None:
    data = fetch_response_data(url, params)
    return data.text


def fetch_car_activity(id_: int) -> dict[str, int] | None:
    # car_activity_info = fetch_json_response_data(
    #     f"{c.AUTO_RIA_BASE_API_URL}/auto/used/autos/{id_}/statistic?user_id={c.AUTO_RIA_USER_ID}&api_key={c.AUTO_RIA_API_KEY}")
    views = fetch_plain_text_response_data(
        f"{c.AUTO_RIA_BASE_URL}/bu/final_page/views/{id_}/"
    )
    favorites_amount = fetch_json_response_data(f"{c.AUTO_RIA_BASE_URL}/notepad/api/auto/statistic/{id_}/")
    return {
        "views_amount": int(views),
        "favorites_amount": favorites_amount.get("addCount")
    } if views else None


def fetch_auto_disks(auto_id: int, make: str, model: str, year: int) -> WheelsData | None:
    modifications_response = fetch_json_response_data(
        f"{c.WHEEL_SIZE_BASE_API_URL}/modifications/?make={make}&model={model}&year={year}&user_key={c.WHEEL_SIZE_USER_KEY}")
    modifications = modifications_response["data"]
    if len(modifications) > 0:
        slug = modifications[0]["slug"]
        search_by_model_response = fetch_json_response_data(
            f"{c.WHEEL_SIZE_BASE_API_URL}/search/by_model/?make={make}&model={model}&year={year}&modification={slug}&user_key={c.WHEEL_SIZE_USER_KEY}")
        search_by_model = search_by_model_response.get("data")
        if search_by_model and len(search_by_model) > 0:
            auto_wheels_data = search_by_model[0]
            wheel_pcd = auto_wheels_data["technical"]["bolt_pattern"]
            wheels = auto_wheels_data["wheels"]
            radiuses: list[float] = []
            ets: list[float] = []
            widths: list[float] = []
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
            min_radius, max_radius, min_et, max_et, min_width, max_width = (0.0,) * 6
            if radiuses:
                min_radius, max_radius = min(radiuses), max(radiuses)
            if ets:
                min_et, max_et = min(ets), max(ets)
            if widths:
                min_width, max_width = min(widths), max(widths)
            return {"min_radius": min_radius,
                    "max_radius": max_radius,
                    "min_et": min_et,
                    "max_et": max_et,
                    "min_width": min_width,
                    "max_width": max_width,
                    "pcd": wheel_pcd
                    }
        else:
            logger.warning(
                f"Wheel-Size: There are no disks for: id: {auto_id} vendor: {make}, model: {model}, year: {year}")
    else:
        logger.warning(
            f"Wheel-Size: There are no modifications for: id: {auto_id} vendor: {make}, model: {model}, year: {year}")


def fetch_used_auto_data(auto_id_val: int) -> CarData | None:
    auto_info = auto_ria_fetch_json_response_data(
        f"{c.AUTO_RIA_BASE_API_URL}/auto/info?api_key={c.AUTO_RIA_API_KEY}&auto_id={auto_id_val}")
    if not auto_info:
        return
    auto_parameters = auto_info.get("autoData")
    make: str = auto_info["markNameEng"]
    model: str = auto_info["modelNameEng"]
    year: int = auto_parameters["year"]
    race: int = auto_parameters["raceInt"]
    announcement_created_at: datetime = datetime.fromisoformat(auto_info["addDate"])
    price: int = auto_info["USD"]
    link_to_view: str = "https://auto.ria.com" + auto_info["linkToView"]
    wheels_data = fetch_auto_disks(auto_id_val, make, model, year)
    return {"car_id": auto_id_val,
            "price": price,
            "is_new": False,
            "make": make,
            "model": model,
            "year": year,
            "race_int": race,
            "announcement_created_at": announcement_created_at,
            "car_page_url": link_to_view,
            "wheels_data": wheels_data}


def fetch_new_auto_data(auto_id_val: int) -> CarData | None:
    auto_info = auto_ria_fetch_json_response_data(
        f"{c.AUTO_RIA_BASE_API_URL}/auto/new/auto/{auto_id_val}?api_key={c.AUTO_RIA_API_KEY}")
    if not auto_info:
        return
    make, model, year, announcement_created_at, price, link_to_view, views_amount = auto_info["marka"].lower(), auto_info[
        "model"].lower(), \
        auto_info["year"], datetime.fromisoformat(
        auto_info["updatedDate"]), auto_info[
        "priceUsd"], auto_info["linkAuto"], auto_info["viewCount"]
    wheels_data = fetch_auto_disks(auto_id_val, make, model, year)
    return {"car_id": auto_id_val,
            "price": price,
            "is_new": True,
            "make": make,
            "model": model,
            "year": year,
            "announcement_created_at": announcement_created_at,
            "car_page_url": link_to_view,
            "wheels_data": wheels_data,
            "views_amount": views_amount}


def fetch_auto_data(searched_auto_data: SearchResultCommonDataDict) -> CarData | None:
    auto_id, auto_type = int(searched_auto_data["id"]), searched_auto_data["type"]
    match auto_type:
        case "UsedAuto":
            return fetch_used_auto_data(auto_id)
        case "NewAuto" | "OfferOfTheDay":
            return fetch_new_auto_data(auto_id)
