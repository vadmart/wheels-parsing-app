import backend.src.config as c
import logging

import requests
from requests import Response

logger = logging.getLogger(__name__)


def fetch_response_data(url: str, params: dict = None) -> Response:
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response


def fetch_json_response_data(url: str, params: dict = None) -> dict:
    data = fetch_response_data(url, params)
    return data.json()


def fetch_plain_text_response_data(url: str, params: dict = None) -> str:
    data = fetch_response_data(url, params)
    return data.text
