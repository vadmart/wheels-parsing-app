import logging
from backend.src import config
from backend.src.helpers.api import fetch_json_response_data
from backend.src.type.api_data import WheelsData
from backend.src.wheel_size.api.types.modifications import Modifications
from backend.src.wheel_size.api.types.search_by_model import SearchByModel

logger = logging.getLogger(__name__)


def fetch_modifications(make: str, model: str, year: int) -> Modifications:
    json_response = fetch_json_response_data(
        f"{config.WHEEL_SIZE_BASE_API_URL}/modifications/?make={make}&model={model}&year={year}&user_key={config.WHEEL_SIZE_USER_KEY}")
    return Modifications.model_validate(json_response)


def fetch_search_by_model(make: str, model: str, year: int, modification_slug: str) -> SearchByModel:
    json_response = fetch_json_response_data(
        f"{config.WHEEL_SIZE_BASE_API_URL}/search/by_model/?make={make}&model={model}&year={year}&modification={modification_slug}&user_key={config.WHEEL_SIZE_USER_KEY}")
    return SearchByModel.model_validate(json_response)


def fetch_auto_disks(make: str, model: str, year: int) -> WheelsData | None:
    modifications_response = fetch_modifications(make, model, year)
    modification_auto_data_list = modifications_response.data
    if len(modification_auto_data_list) > 0:
        min_radius, max_radius, min_et, max_et, min_width, max_width = (0.0,) * 6
        modification = modification_auto_data_list[0]
        slug = modification.slug
        search_by_model_response = fetch_search_by_model(make, model, year, slug)
        search_by_model = search_by_model_response.data
        if search_by_model and len(search_by_model) > 0:
            auto_wheels_data = search_by_model[0]
            wheel_pcd = auto_wheels_data.technical.bolt_pattern
            wheels = auto_wheels_data.wheels
            radii: list[float] = []
            ets: list[float] = []
            widths: list[float] = []
            for wheel in wheels:
                front = wheel.front
                if front.rim_diameter:
                    radii.append(front.rim_diameter)
                if front.rim_offset:
                    ets.append(front.rim_offset)
                if front.rim_width:
                    widths.append(front.rim_width)
                rear = wheel.rear
                if rear.rim_diameter:
                    radii.append(rear.rim_diameter)
                if rear.rim_offset:
                    ets.append(rear.rim_offset)
                if rear.rim_width:
                    widths.append(rear.rim_width)
            if radii:
                min_radius, max_radius = min(radii), max(radii)
            if ets:
                min_et, max_et = min(ets), max(ets)
            if widths:
                min_width, max_width = min(widths), max(widths)
            return WheelsData(**{"min_radius": min_radius,
                                 "max_radius": max_radius,
                                 "min_et": min_et,
                                 "max_et": max_et,
                                 "min_width": min_width,
                                 "max_width": max_width,
                                 "pcd": wheel_pcd
                                 })
        else:
            logger.warning(
                f"Wheel-Size: There are no disks for: vendor: {make}, model: {model}, year: {year}")
            return None
    else:
        logger.warning(
            f"Wheel-Size: There are no modifications for: vendor: {make}, model: {model}, year: {year}")
        return None
