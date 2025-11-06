import requests
import logging
from backend.src.auto_ria.services.remaining_requests_counter import RemainingRequestsCounter
from backend.src import config
from backend.src.auto_ria.types.api import SearchedAuto, UsedAutoAnnouncementInfo, SearchResultCommonData, \
    NewAutoAnnouncementInfo

from backend.src.helpers.api import fetch_json_response_data, fetch_plain_text_response_data
from backend.src.type.api_data import AnnouncementStatistics
from backend.src.type.parser_data import ParserParams

logger = logging.getLogger(__name__)


def auto_ria_fetch_json_response_data(url: str,
                                      params: ParserParams = None) -> dict | None:
    try:
        data = fetch_json_response_data(url=url, params=params)
        if data:
            RemainingRequestsCounter().decrease()
            return data
    except requests.exceptions.RequestException as e:
        if e.response.status_code == 429:
            logger.warning("AUTO_RIA: requests limit exceeded.")
            RemainingRequestsCounter().reset()


def auto_ria_search_auto(params: ParserParams = None) -> SearchedAuto | None:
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


def auto_ria_fetch_car_activity(id_: int) -> AnnouncementStatistics:
    # car_activity_info = fetch_json_response_data(
    #     f"{c.AUTO_RIA_BASE_API_URL}/auto/used/autos/{id_}/statistic?user_id={c.AUTO_RIA_USER_ID}&api_key={c.AUTO_RIA_API_KEY}")
    views = fetch_plain_text_response_data(
        f"{config.AUTO_RIA_BASE_URL}/bu/final_page/views/{id_}/"
    )
    favorites_amount = fetch_json_response_data(f"{config.AUTO_RIA_BASE_URL}/notepad/api/auto/statistic/{id_}/")
    return AnnouncementStatistics(views_amount=int(views),
                                  favorites_amount=favorites_amount.get("addCount"))
