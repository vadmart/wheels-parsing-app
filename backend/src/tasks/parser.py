from datetime import datetime

from typing_extensions import Any, Dict

from backend.src.auto_ria.helpers.api import auto_ria_search_auto, auto_ria_fetch_auto_data, \
    auto_ria_fetch_car_activity, auto_ria_fetch_announcement_data
from sqlmodel import Session

from backend.src.config import AUTO_RIA_BASE_URL
from backend.src.db.new_models import engine, BaseModel, CarBrand, CarModel, WheelWidthsRange, WheelETsRange, \
    WheelRadiiRange, Car, Announcement, ActualCarActivity, ExternalBrandID, ServiceName, ExternalModelID
from backend.src import celery_app
from backend.src.type.api_data import CarData, CarBrandData, CarModelData, WheelWidthsRangeData, WheelETsRangeData, \
    WheelRadiiRangeData, AnnouncementData, ActualCarActivityData, ExternalBrandIDData, ExternalModelIDData
from backend.src.wheel_size.helpers.api import fetch_auto_disks


# from backend.src.helpers.utils import get_or_create_actual_car_activity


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
    with Session(engine) as session:
        # redis = c.redis_client()
        # with redis.pubsub() as listener:
        #     listener.subscribe("sse:general")
        for page in range(start_page, end_page + 1):
            params["page"] = page
            searched_announcements = auto_ria_search_auto(params=params)
            if searched_announcements:
                for searched_announcement_common_data in searched_announcements.result.search_result_common.data:
                    announcement_info = auto_ria_fetch_announcement_data(int(searched_announcement_common_data.id))
                    if announcement_info is None:
                        continue
                    is_announcement_new = True if searched_announcement_common_data.type == "NewAuto" else False
                    car_brand = CarBrand.get_or_create(session, CarBrandData(car_brand_name=announcement_info.markName))
                    ExternalBrandID.get_or_create(session,
                                                  ExternalBrandIDData(car_brand=car_brand, service_name=ServiceName.AUTO_RIA, external_id=str(announcement_info.markId)))
                    ExternalBrandID.get_or_create(session,
                                                  ExternalBrandIDData(car_brand=car_brand, service_name=ServiceName.WHEEL_SIZE, external_id=announcement_info.markNameEng))
                    car_model = CarModel.get_or_create(session, CarModelData(car_brand=car_brand,
                                                                             car_model_name=announcement_info.modelName))
                    ExternalModelID.get_or_create(session, ExternalModelIDData(car_model=car_model,
                                                                               service_name=ServiceName.AUTO_RIA,
                                                                               external_id=str(announcement_info.modelId)))
                    ExternalModelID.get_or_create(
                        session, ExternalModelIDData(car_model=car_model, service_name=ServiceName.WHEEL_SIZE,
                                                      external_id=announcement_info.modelNameEng)
                    )
                    wheels_data = fetch_auto_disks(announcement_info.autoData.autoId,
                                                   announcement_info.markNameEng,
                                                   announcement_info.modelNameEng,
                                                   announcement_info.autoData.year)
                    wheel_widths_range, wheel_ets_range, wheel_radii_range = None, None, None
                    if wheels_data:
                        wheel_widths_range = WheelWidthsRange.get_or_create(session, WheelWidthsRangeData(
                            wheel_min_width=wheels_data.min_width, wheel_max_width=wheels_data.max_width))
                        wheel_ets_range = WheelETsRange.get_or_create(session,
                                                                      WheelETsRangeData(wheel_min_et=wheels_data.min_et,
                                                                                        wheel_max_et=wheels_data.max_et))
                        wheel_radii_range = WheelRadiiRange.get_or_create(session, WheelRadiiRangeData(
                            wheel_min_radius=wheels_data.min_radius, wheel_max_radius=wheels_data.max_radius))
                    car = Car.get_or_create(session, CarData(car_model=car_model,
                                                             year_of_issue=announcement_info.autoData.year,
                                                             wheel_radii_range=wheel_radii_range,
                                                             wheel_widths_range=wheel_widths_range,
                                                             wheel_ets_range=wheel_ets_range,
                                                             wheel_pcd=wheels_data.pcd if wheels_data else None))
                    announcement = Announcement.get_or_create(session, AnnouncementData(
                        external_announcement_id=int(searched_announcement_common_data.id),
                        is_new=is_announcement_new,
                        car_race=announcement_info.autoData.raceInt,
                        announcement_created_at=datetime.fromisoformat(announcement_info.addDate),
                        announcement_page_url=AUTO_RIA_BASE_URL + announcement_info.linkToView,
                        car=car,
                        ))
                    announcement_statistics = auto_ria_fetch_car_activity(announcement.external_announcement_id)
                    ActualCarActivity.get_or_create(session, ActualCarActivityData(announcement=announcement,
                                                                                   views_amount=announcement_statistics.views_amount,
                                                                                   favorites_amount=announcement_statistics.favorites_amount,
                                                                                   price=announcement_info.USD))
                    # actual_car_activity = auto_ria_fetch_auto_data(searched_announcement_common_data) # get_or_create_actual_car_activity(session, searched_announcement_common_data) #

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
