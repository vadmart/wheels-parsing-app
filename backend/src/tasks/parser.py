import json

from typing_extensions import Any, Dict

import backend.src.config as c
from backend.src.auto_ria.helpers.api import auto_ria_search_auto, auto_ria_fetch_auto_data, auto_ria_fetch_car_activity
from backend.src.db.utils import get_or_create_announcement, get_or_create_actual_car_activity
from sqlalchemy.orm import Session

from backend.src.db.new_models import ActualCarActivity
from backend.src.db.database import engine
from backend.src import celery_app
from backend.src.helpers.utils import serialize_actual_car_activity
from backend.src.type.api_data import ActualCarActivityData, AnnouncementStatistics


@celery_app.app.task
def start_parser(start_page: int = 1,
                 end_page: int = 1,
                 count: int = 100,
                 car_brand_id: str = None,
                 car_model_id: str = None):
    params: Dict[str, Any] = {
        "marka_id[0]": car_brand_id,
        "model_id[0]": car_model_id
    }
    with Session(engine) as ses:
        # redis = c.redis_client()
        # with redis.pubsub() as listener:
        #     listener.subscribe("sse:general")
        for page in range(start_page, end_page + 1):
            params["page"] = page
            searched_announcements = auto_ria_search_auto(params=params)
            if searched_announcements:
                for searched_announcement_common_data in searched_announcements.result.search_result_common.data:
                    announcement_data = auto_ria_fetch_auto_data(searched_announcement_common_data)
                    if not announcement_data:
                        continue
                    announcement = get_or_create_announcement(ses, announcement_data)
                    if announcement.is_new:
                        announcement_statistics = AnnouncementStatistics(views_amount=announcement_data.views_amount)
                    else:
                        announcement_fetched_statistics = auto_ria_fetch_car_activity(
                            id_=announcement_data.announcement_id)
                        announcement_statistics = (
                            AnnouncementStatistics(views_amount=announcement_fetched_statistics.views_amount,
                                                   favorites_amount=announcement_fetched_statistics.favorites_amount
                                                   ))
                    aca_data = ActualCarActivityData(announcement=announcement, views_amount=announcement_statistics.views_amount,
                                                     favorites_amount=announcement_statistics.favorites_amount,
                                                     price=announcement_data.price)
                    aca = ActualCarActivity.get_or_create(ses, aca_data)
                    # aca_ser = serialize_actual_car_activity(ses, aca)
                    # print(json.dumps(aca_ser))
                    # redis.publish("sse:general", json.dumps([aca_ser]))

# def extract_brands_from_cars_list(cars: list[CarBrandRedis]) -> set[str]:
#     return {car["name"] for car in cars} if cars else {}
#
#
# def parse_brands_and_models() -> None:
#     cars = get_cars()
#     brands = extract_brands_from_cars_list(cars)
#     for brand in c.MARKS_AND_IDS:
#         if brand not in brands:
#             brand_id = c.MARKS_AND_IDS[brand]
#             brand_data: CarBrandRedis = {"name": brand, "value": brand_id, "models": []}
#             models = auto_ria_fetch_json_response_data(
#                 f"{c.AUTO_RIA_BASE_API_URL}/auto/categories/1/marks/{brand_id}/models?api_key={c.AUTO_RIA_API_KEY}")
#             if type(models) == list:
#                 for model in models:
#                     brand_data["models"].append(model)
#                 cars.append(brand_data)
#                 set_cars(cars)
#             else:
#                 break
#
# def add_urls_to_cars_records():
#     ses = SessionFactory()
#     cars = ses.scalars(select(Car)).all()
#     for car in cars:
#         car_info = auto_ria_fetch_json_response_data(
#             f"{c.AUTO_RIA_BASE_API_URL}/auto/info?api_key={c.AUTO_RIA_API_KEY}&auto_id={car.car_id}")
#         car_url = "https://auto.ria.com" + car_info["linkToView"]
#         car.car_page_url = car_url
#         ses.commit()
#
#
#
# def main(**kwargs):
#     session = SessionFactory()
#     start_parser(session, start_page=1, end_page=3)
#
#
# if __name__ == "__main__":
#     add_urls_to_cars_records()
# try:
# parse_brands_and_models()
# except Exception as e:
#     logger.error(e, exc_info=True)
