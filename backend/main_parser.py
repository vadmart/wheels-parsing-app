from backend.auto_ria.helpers.api import auto_ria_fetch_json_response_data
from backend.db.session import get_session
from backend.db.utils import create_auto_with_wheels
from backend.helpers.api import fetch_auto_data
from helpers.api import fetch_car_activity
from sqlalchemy.orm import Session

from db.models import ActualCarActivity
from config import AUTO_RIA_API_KEY


def start_parser(ses: Session,
                 start_page: int = 1,
                 end_page: int = 1,
                 count: int = 100,
                 car_brand_id: int = None,
                 car_model_id: int = None):
    for page in range(start_page, end_page + 1):
        url = f"https://developers.ria.com/auto/search/?api_key={AUTO_RIA_API_KEY}&page={page}&count={count}&marka_id[0]={car_brand_id}"
        if car_model_id:
            url += f"&model_id[0]={car_model_id}"
        searched_autos = auto_ria_fetch_json_response_data(
            url)
        if searched_autos:
            for searched_auto_data in searched_autos["result"]["search_result_common"]["data"]:
                auto_data = fetch_auto_data(searched_auto_data)
                if not auto_data:
                    continue
                create_auto_with_wheels(ses, auto_data)
                car_activity = fetch_car_activity(id_=auto_data["car_id"])
                if not car_activity:
                    continue
                ActualCarActivity.get_or_create(ses, car_id=auto_data["car_id"],
                                                views_amount=car_activity["views_amount"],
                                                favorites_amount=car_activity.get("favorites_amount"),
                                                price=auto_data.get("price"))


def main(**kwargs):
    session = next(get_session())
    start_parser(session, start_page=2, end_page=3)


if __name__ == "__main__":
    # try:
    main()
    # except Exception as e:
    #     logger.error(e, exc_info=True)
