import json

from requests import session

import backend.src.config as c
from backend.src.auto_ria.helpers.api import auto_ria_fetch_json_response_data
from backend.src.db.utils import create_auto_with_wheels
from backend.src.helpers.api import fetch_auto_data
from backend.src.helpers.api import fetch_car_activity
from sqlalchemy.orm import Session

from backend.src.db.models import ActualCarActivity, Car
from backend.src.db.database import engine
from backend.src import celery_app
from backend.src.helpers.utils import serialize_actual_car_activity


@celery_app.app.task
def start_parser(start_page: int = 1,
                 end_page: int = 1,
                 count: int = 100,
                 car_brand_id: int = None,
                 car_model_id: int = None):
    with Session(engine) as ses:
        redis = c.redis_client()
        with redis.pubsub() as listener:
            listener.subscribe("sse:general")
            for page in range(start_page, end_page + 1):
                url = f"{c.AUTO_RIA_BASE_API_URL}/auto/search/?api_key={c.AUTO_RIA_API_KEY}&page={page}"
                if car_brand_id:
                    url += f"&marka_id[0]={car_brand_id}"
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
                        aca = ActualCarActivity.create(ses, car_id=auto_data["car_id"],
                                                        views_amount=auto_data["views_amount"] if "views_amount" in auto_data
                                                        else car_activity["views_amount"],
                                                        favorites_amount=car_activity.get("favorites_amount"),
                                                        price=auto_data.get("price"))
                        aca_ser = serialize_actual_car_activity(ses, aca)
                        print(json.dumps(aca_ser))
                        redis.publish("sse:general", json.dumps([aca_ser]))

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
