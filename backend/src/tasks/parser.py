import json
from datetime import datetime

from typing_extensions import Any, Dict

from backend.src.auto_ria.helpers.api import auto_ria_search_auto, \
    auto_ria_fetch_car_activity, auto_ria_fetch_announcement_data
from sqlmodel import Session

from backend.src.config import AUTO_RIA_BASE_URL, redis_client
from backend.src.db.new_models import engine, CarBrand, CarModel, WheelWidthsRange, WheelETsRange, \
    WheelRadiiRange, Car, Announcement, ActualCarActivity, ExternalBrandID, ServiceName, ExternalModelID
from backend.src.db.public_models import ActualCarActivityPublic
from backend.src import celery_app
from backend.src.type.api_data import CarData, CarBrandData, CarModelData, WheelWidthsRangeData, WheelETsRangeData, \
    WheelRadiiRangeData, AnnouncementData, ActualCarActivityData, ExternalBrandIDData, ExternalModelIDData
from backend.src.wheel_size.helpers.api import fetch_auto_disks
from slugify import slugify


# from backend.src.helpers.utils import get_or_create_actual_car_activity


@celery_app.app.task
def start_parser(start_page: int = 1,
                 end_page: int = 1,
                 count: int = 100,
                 selected_car_brand_id: str = None,
                 selected_car_model_id: str = None):
    params: Dict[str, Any] = {
        "marka_id[0]": selected_car_brand_id,
        "model_id[0]": selected_car_model_id
    }
    red = redis_client()
    with red.pubsub() as ps:
        with Session(engine) as session:
            # redis = c.redis_client()
            # with redis.pubsub() as listener:
            #     listener.subscribe("sse:general")
            for page in range(start_page, end_page + 1):
                params["page"] = page
                searched_announcements = auto_ria_search_auto(params=params)
                if searched_announcements:
                    for searched_announcement_common_data in searched_announcements.result.search_result_common.data:
                        announcement_info = auto_ria_fetch_announcement_data(searched_announcement_common_data)
                        if announcement_info is None:
                            continue
                        is_announcement_new = True if searched_announcement_common_data.type == "NewAuto" else False
                        car_brand_id, car_brand_name, car_brand_slug = (
                            announcement_info.markaId if is_announcement_new else announcement_info.markId,
                            announcement_info.marka if is_announcement_new else announcement_info.markName,
                            slugify(announcement_info.marka) if is_announcement_new else announcement_info.markNameEng)
                        car_brand = CarBrand.get_or_create(session, CarBrandData(car_brand_name=car_brand_name))
                        car_model_id, car_model_name, car_model_slug = (
                            announcement_info.modelId,
                            announcement_info.model if is_announcement_new else announcement_info.modelName,
                            slugify(announcement_info.model) if is_announcement_new else announcement_info.modelNameEng)
                        year_of_issue = announcement_info.year if is_announcement_new else announcement_info.autoData.year
                        announcement_created_at = announcement_info.updatedDate if is_announcement_new else announcement_info.addDate
                        announcement_link = announcement_info.linkAuto if is_announcement_new else AUTO_RIA_BASE_URL + announcement_info.linkToView
                        ExternalBrandID.get_or_create(session,
                                                      ExternalBrandIDData(car_brand=car_brand,
                                                                          service_name=ServiceName.AUTO_RIA,
                                                                          external_id=str(car_brand_id)))
                        wheel_size_car_brand_id = ExternalBrandID.get_or_create(session,
                                                      ExternalBrandIDData(car_brand=car_brand,
                                                                          service_name=ServiceName.WHEEL_SIZE,
                                                                          external_id=car_brand_slug))
                        car_model = CarModel.get_or_create(session, CarModelData(car_brand=car_brand,
                                                                                 car_model_name=car_model_name))
                        ExternalModelID.get_or_create(session, ExternalModelIDData(car_model=car_model,
                                                                                   service_name=ServiceName.AUTO_RIA,
                                                                                   external_id=str(
                                                                                       car_model_id)))
                        wheel_size_car_model_id = ExternalModelID.get_or_create(
                            session, ExternalModelIDData(car_model=car_model, service_name=ServiceName.WHEEL_SIZE,
                                                         external_id=car_model_slug)
                        )
                        wheels_data = fetch_auto_disks(wheel_size_car_brand_id.external_id,
                                                       wheel_size_car_model_id.external_id,
                                                       year_of_issue)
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
                                                                 year_of_issue=year_of_issue,
                                                                 wheel_radii_range=wheel_radii_range,
                                                                 wheel_widths_range=wheel_widths_range,
                                                                 wheel_ets_range=wheel_ets_range,
                                                                 wheel_pcd=wheels_data.pcd if wheels_data else None))
                        announcement = Announcement.get_or_create(session, AnnouncementData(
                            external_announcement_id=int(searched_announcement_common_data.id),
                            is_new=is_announcement_new,
                            car_race=announcement_info.autoData.raceInt if not is_announcement_new else None,
                            announcement_created_at=datetime.fromisoformat(announcement_created_at),
                            announcement_page_url=announcement_link,
                            car=car,
                        ))
                        announcement_statistics = auto_ria_fetch_car_activity(announcement.external_announcement_id)
                        actual_car_activity = ActualCarActivity.get_or_create(session, ActualCarActivityData(announcement=announcement,
                                                                                       views_amount=announcement_info.viewCount if is_announcement_new else announcement_statistics.views_amount,
                                                                                       favorites_amount=announcement_statistics.favorites_amount,
                                                                                       price=announcement_info.priceUsd if is_announcement_new else announcement_info.USD))
                        actual_car_activity_public = ActualCarActivityPublic.model_validate(actual_car_activity)
                        ps.subscribe("sse:general")
                        red.publish("sse:general", actual_car_activity_public.model_dump_json())
                    # actual_car_activity = auto_ria_fetch_auto_data(searched_announcement_common_data) # get_or_create_actual_car_activity(session, searched_announcement_common_data) #

                    # aca_ser = serialize_actual_car_activity(ses, aca)
                    # print(json.dumps(aca_ser))
