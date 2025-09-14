import requests
import logging
from backend.src.auto_ria.services.remaining_requests_counter import RemainingRequestsCounter
from backend.src import config
from backend.src.auto_ria.types.api import SearchedAuto, UsedAutoAnnouncementInfo, SearchResultCommonData, NewAutoAnnouncementInfo

from backend.src.helpers.api import fetch_json_response_data, fetch_plain_text_response_data
from backend.src.type.api_data import AnnouncementStatistics

logger = logging.getLogger(__name__)


def auto_ria_fetch_json_response_data(url: str,
                                      params: dict = None) -> dict | None:
    try:
        data = fetch_json_response_data(url=url, params=params)
        if data:
            RemainingRequestsCounter().decrease()
            return data
    except requests.exceptions.RequestException as e:
        if e.response.status_code == 429:
            RemainingRequestsCounter().reset()


def auto_ria_search_auto(params: dict = None) -> SearchedAuto | None:
    url = f"{config.AUTO_RIA_BASE_API_URL}/auto/search/?api_key={config.AUTO_RIA_API_KEY}"
    response_data = auto_ria_fetch_json_response_data(url=url, params=params)
    return SearchedAuto(**response_data) if response_data else None


def auto_ria_fetch_announcement_data(searched_announcement_common_data: SearchResultCommonData,
                                     params: dict = None) -> UsedAutoAnnouncementInfo | NewAutoAnnouncementInfo | None:
    auto_id = int(searched_announcement_common_data.id)
    match searched_announcement_common_data.type:
        case "UsedAuto":
            url = f"{config.AUTO_RIA_BASE_API_URL}/auto/info?api_key={config.AUTO_RIA_API_KEY}&auto_id={auto_id}"
            response = auto_ria_fetch_json_response_data(url, params)
            return UsedAutoAnnouncementInfo(**response) if response else None
        case "NewAuto" | "OfferOfTheDay":
            url = f"{config.AUTO_RIA_BASE_API_URL}/auto/new/auto/{auto_id}?api_key={config.AUTO_RIA_API_KEY}"
            response = auto_ria_fetch_json_response_data(url, params)
            return NewAutoAnnouncementInfo(**response) if response else None
        case _:
            raise ValueError("An incorrect type of announcement was received.")


# def auto_ria_fetch_used_auto_data(auto_id_val: int) -> ActualCarActivity | None:
#     auto_info = auto_ria_fetch_data(auto_id_val)
#     if not auto_info:
#         return None
#     link_to_view: str = "https://auto.ria.com" + auto_info.linkToView
#     wheels_data = fetch_auto_disks(auto_id_val,
#                                    auto_info.markNameEng,
#                                    auto_info.modelNameEng,
#                                    auto_info.autoData.year)
#     car_brand = CarBrand(car_brand_name=auto_info.markName)
#     car_model = CarModel(car_brand=car_brand, car_model_name=auto_info.modelName)
#     car = Car(car_model=car_model,
#               year_of_issue=auto_info.autoData.year,
#               wheel_pcd=wheels_data.pcd,
#               wheel_radii_range=WheelRadiiRange(wheel_min_radius=wheels_data.min_radius,
#                                                 wheel_max_radius=wheels_data.max_radius),
#               wheel_ets_range=WheelETsRange(wheel_min_et=wheels_data.min_et, wheel_max_et=wheels_data.max_et),
#               wheel_widths_range=WheelWidthsRange(wheel_min_width=wheels_data.min_width,
#                                                   wheel_max_width=wheels_data.max_width))
#     announcement = Announcement(external_announcement_id=auto_id_val,
#                                 is_new=False,
#                                 car_race=auto_info.autoData.raceInt,
#                                 announcement_created_at=datetime.fromisoformat(auto_info.addDate),
#                                 announcement_page_url=link_to_view,
#                                 car=car)
#     return ActualCarActivity(announcement=announcement,
#                              fact_created_at=datetime.now(),
#                              price=auto_info.USD)


# TODO: reimplement 'auto_ria_fetch_new_auto_data'
# def auto_ria_fetch_new_auto_data(auto_id_val: int) -> Announcement | None:
#     auto_info = auto_ria_fetch_json_response_data(
#         f"{config.AUTO_RIA_BASE_API_URL}/auto/new/auto/{auto_id_val}?api_key={config.AUTO_RIA_API_KEY}")
#     if not auto_info:
#         return None
#     make, model, year, announcement_created_at, price, link_to_view, views_amount = auto_info["marka"].lower(), \
#         auto_info[
#             "model"].lower(), \
#         auto_info["year"], datetime.fromisoformat(
#         auto_info["updatedDate"]), auto_info[
#         "priceUsd"], auto_info["linkAuto"], auto_info["viewCount"]
#     wheels_data = fetch_auto_disks(auto_id_val, make, model, year)
#     car_brand = CarBrand(car_brand_name=auto_info.markName)
#     car_model = CarModel(car_brand=car_brand, car_model_name=auto_info.modelName)
#     car = Car(car_model=car_model,
#               year_of_issue=year,
#               wheel_radii_range=WheelRadiiRange(wheel_min_radius=wheels_data.min_radius,
#                                                 wheel_max_radius=wheels_data.max_radius),
#               wheel_ets_range=WheelETsRange(wheel_min_et=wheels_data.min_et, wheel_max_et=wheels_data.max_et),
#               wheel_widths_range=WheelWidthsRange(wheel_min_width=wheels_data.min_width,
#                                                   wheel_max_width=wheels_data.max_width))
#     return Announcement(external_announcement_id=auto_id_val,
#     is_new=False,
#     announcement_created_at=announcement_created_at,
#     announcement_page_url=link_to_view,
#     car=car)


# def auto_ria_fetch_auto_data(searched_auto_data: SearchResultCommonData) -> ActualCarActivity | None:
#     auto_id, auto_type = int(searched_auto_data.id), searched_auto_data.type
#     match auto_type:
#         case "UsedAuto":
#             return auto_ria_fetch_used_auto_data(auto_id)
#         # case "NewAuto" | "OfferOfTheDay":
#         #     return auto_ria_fetch_new_auto_data(auto_id)
#     return None


def auto_ria_fetch_car_activity(id_: int) -> AnnouncementStatistics:
    # car_activity_info = fetch_json_response_data(
    #     f"{c.AUTO_RIA_BASE_API_URL}/auto/used/autos/{id_}/statistic?user_id={c.AUTO_RIA_USER_ID}&api_key={c.AUTO_RIA_API_KEY}")
    views = fetch_plain_text_response_data(
        f"{config.AUTO_RIA_BASE_URL}/bu/final_page/views/{id_}/"
    )
    favorites_amount = fetch_json_response_data(f"{config.AUTO_RIA_BASE_URL}/notepad/api/auto/statistic/{id_}/")
    return AnnouncementStatistics(views_amount=int(views),
                                  favorites_amount=favorites_amount.get("addCount"))
