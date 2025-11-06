import logging
from backend.src import config
from backend.src.helpers.api import fetch_json_response_data
from backend.src.type.api_data import WheelsData

logger = logging.getLogger(__name__)


def fetch_auto_disks(make: str, model: str, year: int) -> WheelsData | None:
    modifications_response = fetch_json_response_data(
        f"{config.WHEEL_SIZE_BASE_API_URL}/modifications/?make={make}&model={model}&year={year}&user_key={config.WHEEL_SIZE_USER_KEY}")
    modifications = modifications_response["data"]
    if len(modifications) > 0:
        min_radius, max_radius, min_et, max_et, min_width, max_width = (0.0,) * 6
        radiuses: list[float] = []
        ets: list[float] = []
        widths: list[float] = []
        wheel_pcd = None
        for modification in modifications:
            slug = modification["slug"]
            search_by_model_response = fetch_json_response_data(
                f"{config.WHEEL_SIZE_BASE_API_URL}/search/by_model/?make={make}&model={model}&year={year}&modification={slug}&user_key={config.WHEEL_SIZE_USER_KEY}")
            search_by_model = search_by_model_response.get("data")
            if search_by_model and len(search_by_model) > 0:
                auto_wheels_data = search_by_model[0]
                wheel_pcd = auto_wheels_data["technical"]["bolt_pattern"]
                wheels = auto_wheels_data["wheels"]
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
            if radiuses:
                min_radius, max_radius = min(radiuses), max(radiuses)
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
