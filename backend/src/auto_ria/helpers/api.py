import requests
import logging
from requests import Response
from backend.src.auto_ria.services.remaining_requests_counter import RemainingRequestsCounterSingleton as CounterSingleton

logger = logging.getLogger(__name__)

def auto_ria_fetch_response_data(url: str, params: dict = None) -> Response | None:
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
        return


def auto_ria_fetch_json_response_data(url: str, params: dict = None) -> dict | None:
    data = auto_ria_fetch_response_data(url, params)
    return data.json() if data else None