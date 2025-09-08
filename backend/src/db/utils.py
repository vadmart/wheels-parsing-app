import logging

from sqlmodel import select

# from backend.src.db.models import WheelWidthRange, WheelETRange, WheelRadiusesRange, Car
from backend.src.db.new_models import WheelWidthsRange, WheelETsRange, WheelRadiiRange, Car, Session, CarBrand, \
    CarModel, Announcement, ExternalBrandID, BaseModel, ExternalModelID, ActualCarActivity
from backend.src.type.api_data import AnnouncementData, WheelsData, CarData, CarBrandData, CarModelData, \
    ActualCarActivityData, ExternalServiceIDData, WheelRadiiRangeData

logger = logging.getLogger(__name__)


def get_or_create_wheel_widths_range(session: Session, wheels_data: WheelsData) -> WheelWidthsRange:
    wwr: WheelWidthsRange = session.exec(
        select(WheelWidthsRange).where(WheelWidthsRange.wheel_min_width == wheels_data.min_width)
        .where(WheelWidthsRange.wheel_max_width == wheels_data.max_width)).first()
    if not wwr:
        wwr = WheelWidthsRange(wheel_min_width=wheels_data.min_width, wheel_max_width=wheels_data.max_width)
        session.add(wwr)
        session.commit()
        session.refresh(wwr)
    return wwr


def get_or_create_wheel_ets_range(session: Session, wheels_data: WheelsData) -> WheelETsRange:
    wetr = session.exec(select(WheelETsRange).where(WheelETsRange.wheel_min_et == wheels_data.min_et,
                                                    WheelETsRange.wheel_max_et == wheels_data.max_et)).first()
    if not wetr:
        wetr = WheelETsRange(wheel_min_et=wheels_data.min_width, wheel_max_et=wheels_data.max_width)
        session.add(wetr)
        session.commit()
        session.refresh(wetr)
    return wetr


def get_or_create_wheel_radii_range(session: Session, wheel_radii_range_data: WheelRadiiRangeData) -> WheelRadiiRange:
    wrr: WheelRadiiRange = session.exec(
        select(WheelRadiiRange).where(WheelRadiiRange.wheel_min_radius == wheel_radii_range_data.wheel_min_radius)
        .where(WheelRadiiRange.wheel_max_radius == wheel_radii_range_data.wheel_max_radius)).first()
    if not wrr:
        wrr = WheelRadiiRange(wheel_min_radius=wheel_radii_range_data.wheel_min_radius, wheel_max_radius=wheel_radii_range_data.wheel_max_radius)
        session.add(wrr)
        session.commit()
        session.refresh(wrr)
    return wrr


def get_or_create_car_brand(session: Session, brand_info: CarBrandData, external_service_id: ExternalServiceIDData) -> CarBrand:
    car_brand: CarBrand = session.exec(select(CarBrand).where(CarBrand.car_brand_name == brand_info.car_brand_name)).first()
    if not car_brand:
        car_brand = CarBrand(car_brand_name=brand_info.car_brand_name)
        car_brand_external_id = ExternalBrandID(car_brand=car_brand, service_name=external_service_id.service_name, external_id=external_service_id.external_id)
        session.add(car_brand_external_id)
        session.commit()
        session.refresh(car_brand)
    else:
        car_brand_external_id = session.exec(select(ExternalBrandID).where(ExternalBrandID.service_name == external_service_id.service_name,
                                                                           ExternalBrandID.external_id == external_service_id.external_id)).first()
        if car_brand_external_id is None:
            car_brand_external_id = ExternalBrandID(car_brand=car_brand, service_name=external_service_id.service_name, external_id=external_service_id.external_id)
            session.add(car_brand_external_id)
            session.commit()
    return car_brand


def get_or_create_car_model(session: Session, model_info: CarModelData, external_service_id: ExternalServiceIDData) -> CarModel:
    car_model: CarModel = session.exec(select(CarModel).where(CarModel.car_model_name == model_info.car_model_name,
                                                              CarBrand.id == model_info.car_brand.id)).first()
    if not car_model:
        car_model = CarModel(car_brand=model_info.car_brand, car_model_name=model_info.car_model_name)
        car_model_external_id = ExternalModelID(car_model=car_model, service_name=external_service_id.service_name, external_id=external_service_id.external_id)
        session.add(car_model_external_id)
        session.commit()
        session.refresh(car_model)
    else:
        car_model_external_id = session.exec(select(ExternalModelID).where(ExternalModelID.service_name == external_service_id.service_name,
                                                                           ExternalModelID.external_id == external_service_id.external_id)).first()
        if car_model_external_id is None:
            car_model_external_id = ExternalModelID(car_model=car_model, service_name=external_service_id.service_name,
                                                    external_id=external_service_id.external_id)
            session.add(car_model_external_id)
            session.commit()
    return car_model


def get_or_create_car(session: Session, car_data: CarData) -> Car:
    wwr = get_or_create_wheel_widths_range(session, car_data.wheels_data)
    wetr = get_or_create_wheel_widths_range(session, car_data.wheels_data)
    wrr = get_or_create_wheel_radii_range(session, car_data.wheels_data)
    car = session.exec(
        select(Car).where(CarBrand.car_brand_name == car_data.make, CarModel.car_model_name == car_data.model,
                          Car.year_of_issue == car_data.year, Car.wheel_widths_range == wwr,
                          Car.wheel_ets_range == wetr, Car.wheel_radiuses_range == wrr)).first()
    if not car:
        car_brand = get_or_create_car_brand(session, CarBrandData(car_brand_name=car_data.make, slug=car_data.make_slug))
        car_model = get_or_create_car_model(session, CarModelData(car_brand=car_brand, car_model_name=car_data.model, slug=car_data.model_slug))
        car = Car(car_brand=car_brand, car_model=car_model, year_of_issue=car_data.year,
                  wheel_widths_range=wwr, wheel_ets_range=wetr, wheel_radii_range=wrr)
        session.add(car)
        session.commit()
        session.refresh(car)
    return car


def get_or_create_announcement(session: Session, announcement_data: AnnouncementData) -> Announcement:
    car = get_or_create_car(session, announcement_data.car_data)
    announcement = session.exec(select(Announcement).where(Announcement.car == car,
                                                           Announcement.is_new == announcement_data.is_new,
                                                           Announcement.car_race == announcement_data.race_int,
                                                           Announcement.announcement_created_at == announcement_data.announcement_created_at,
                                                           Announcement.announcement_page_url == announcement_data.announcement_page_url,
                                                           Announcement.external_announcement_id == announcement_data.announcement_id)).first()
    if not announcement:
        announcement = Announcement(car=car, is_new=announcement_data.is_new, car_race=announcement_data.race_int,
                                    announcement_created_at=announcement_data.announcement_created_at,
                                    announcement_page_url=announcement_data.announcement_page_url,
                                    external_announcement_id=announcement_data.announcement_id)
        session.add(announcement)
        session.commit()
        session.refresh(announcement)
    return announcement


def get_or_create_actual_car_activity(session: Session, actual_car_activity_data: ActualCarActivityData):
    actual_car_activity = session.exec(select(ActualCarActivity).where(ActualCarActivity.announcement == actual_car_activity_data.announcement,
                                                                       ActualCarActivity.favorites_amount == actual_car_activity_data.favorites_amount,
                                                                       ActualCarActivity.views_amount == actual_car_activity_data.views_amount,
                                                                       ActualCarActivity.price == actual_car_activity_data.price)).first()
    if not actual_car_activity:
        actual_car_activity = ActualCarActivity(announcement=actual_car_activity_data.announcement,
                                                favorites_amount=actual_car_activity_data.favorites_amount,
                                                views_amount=actual_car_activity_data.views_amount,
                                                price=actual_car_activity_data.price)
        session.add(actual_car_activity)
        session.commit()
        session.refresh(actual_car_activity)
    return actual_car_activity


def get_or_create(session: Session, model: BaseModel):
    statement = select(model.__class__).filter_by()
    result = session.exec(statement).first()
    if not result:
        session.add(model)
        session.commit()
        session.refresh(model)
    return model
