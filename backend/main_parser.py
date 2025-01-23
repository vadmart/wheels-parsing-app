from backend.db.session import get_session
from backend.db.utils import create_auto_with_wheels
from helpers.api import fetch_json_response_data, fetch_used_auto_data, fetch_car_activity
from sqlalchemy.orm import Session

from db.models import Car, ActualCarActivity
import config
from config import logger, AUTO_RIA_API_KEY


def get_new_auto_data():
    pass


def start_parser(ses: Session, start_page: int = 1, end_page: int = 1, count: int = 10, car_brand_id: int = None):
    for page in range(start_page, end_page + 1):
        searched_autos = fetch_json_response_data(
            f"https://developers.ria.com/auto/search/?api_key={AUTO_RIA_API_KEY}&page={page}&count={count}&marka_id[0]={car_brand_id}")
        if searched_autos:
            for searched_auto_data in searched_autos["result"]["search_result_common"]["data"]:
                auto_id, is_new = int(searched_auto_data["id"]), searched_auto_data["type"]
                is_new = False if searched_auto_data["type"] == "UsedAuto" else True
                if is_new:
                    continue  # TODO: need to add handling of new auto (if it makes sense, if not, just ignore new auto)
                auto_data = fetch_used_auto_data(auto_id)
                if not auto_data:
                    continue
                create_auto_with_wheels(ses, auto_data)
                car_activity = fetch_car_activity(id_=auto_id)
                if not car_activity:
                    continue
                ActualCarActivity.get_or_create(ses, car_id=auto_id,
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
