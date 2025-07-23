import requests
import logging
from requests import Response
from backend.src.auto_ria.services.remaining_requests_counter import \
    RemainingRequestsCounterSingleton as CounterSingleton
from backend.src import config
from backend.src.auto_ria.types.api import SearchedAuto, AutoInfo

logger = logging.getLogger(__name__)


def auto_ria_fetch_response_data(url: str,
                                 params: dict = None) -> Response | None:
    counter = CounterSingleton.get_instance()
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        counter.decrease()
        return response
    except requests.exceptions.RequestException as e:
        logger.error(e)
        if e.response.status_code == 429:
            counter.reset()


def auto_ria_fetch_json_response_data(url: str,
                                      params: dict = None) -> dict | None:
    data = auto_ria_fetch_response_data(url=url, params=params)
    return data.json() if data else None


def auto_ria_search_auto(params: dict = None) -> SearchedAuto | None:
    url = f"{config.AUTO_RIA_BASE_API_URL}/auto/search/?api_key={config.AUTO_RIA_API_KEY}"
    response_data = auto_ria_fetch_json_response_data(url=url, params=params)
    return SearchedAuto(**response_data) if response_data else None


def auto_ria_fetch_auto_data(auto_id: int, params: dict = None) -> AutoInfo | None:
    url = f"{config.AUTO_RIA_BASE_API_URL}/auto/info?api_key={config.AUTO_RIA_API_KEY}&auto_id={auto_id}"
    response_data = auto_ria_fetch_json_response_data(url=url, params=params)
    return AutoInfo(**response_data) if response_data else None
