import requests
from requests import Response

from backend.config import logger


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
