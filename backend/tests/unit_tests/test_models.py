from sqlmodel import select

from backend.src.auto_ria.helpers.api import auto_ria_search_auto, auto_ria_fetch_auto_data
from backend.src.db.new_models import ExternalBrandID, ServiceName, ExternalModelID, CarBrand, WheelRadiiRange
from backend.src.db.utils import (
    get_or_create_car_brand, get_or_create_car_model, get_or_create_wheel_radii_range
)
from backend.src.type.api_data import BrandData, ExternalServiceID, ModelData, WheelsData, WheelRadiiRangeData


################################################# OLD TESTS #################################################
def test_get_or_create_car_brand(fake_db):
    brand = get_or_create_car_brand(fake_db, BrandData(car_brand_name="BMW"),
                                    ExternalServiceID(service_name=ServiceName.WHEEL_SIZE, external_id="bmw"))
    assert brand.car_brand_name == "BMW"
    wheel_size_brand_id = fake_db.exec(select(ExternalBrandID).where(ExternalBrandID.external_id == "bmw")).first()
    assert wheel_size_brand_id.service_name == ServiceName.WHEEL_SIZE
    same_brand = get_or_create_car_brand(fake_db, BrandData(car_brand_name="BMW"),
                                         ExternalServiceID(service_name=ServiceName.AUTO_RIA, external_id="12"))
    assert same_brand.id == brand.id


def test_get_or_create_car_model(fake_db):
    brand = get_or_create_car_brand(fake_db, BrandData(car_brand_name="BMW"),
                                    ExternalServiceID(service_name=ServiceName.WHEEL_SIZE, external_id="bmw"))
    model = get_or_create_car_model(fake_db, ModelData(car_brand=brand, car_model_name="Prius"),
                                    ExternalServiceID(service_name=ServiceName.WHEEL_SIZE, external_id="prius"))
    assert model.car_model_name == "Prius"
    wheel_size_model_id = fake_db.exec(select(ExternalModelID).where(ExternalModelID.external_id == "prius")).first()
    assert wheel_size_model_id.service_name == ServiceName.WHEEL_SIZE
    same_model = get_or_create_car_model(fake_db, ModelData(car_brand=brand, car_model_name="Prius"),
                                         ExternalServiceID(service_name=ServiceName.AUTO_RIA, external_id="12"))
    assert same_model.id == model.id


def test_get_or_create_wheel_radii_range(fake_db):
    wheel_radii_range = get_or_create_wheel_radii_range(fake_db,
                                                        WheelRadiiRangeData(wheel_min_radius=14, wheel_max_radius=20))
    assert wheel_radii_range.wheel_min_radius == 14
    assert wheel_radii_range.wheel_max_radius == 20
    same_wheel_radii_range = get_or_create_wheel_radii_range(fake_db, WheelRadiiRangeData(wheel_min_radius=14,
                                                                                          wheel_max_radius=20))
    assert wheel_radii_range.id == same_wheel_radii_range.id


################################################# NEW TESTS #################################################


def test_get_or_create_wheel_radii_range_NEW(fake_db):
    wheel_radii_range = WheelRadiiRange.get_or_create(fake_db,
                                                        WheelRadiiRangeData(wheel_min_radius=14, wheel_max_radius=20))
    assert wheel_radii_range.wheel_min_radius == 14
    assert wheel_radii_range.wheel_max_radius == 20
    same_wheel_radii_range = get_or_create_wheel_radii_range(fake_db, WheelRadiiRangeData(wheel_min_radius=14,
                                                                                          wheel_max_radius=20))
    assert wheel_radii_range.id == same_wheel_radii_range.id


# def test_get_or_create_wheel_widths_range_NEW(fake_db):
#     wheel_radii_range = WheelRadiiRange.get_or_create(fake_db,
#                                                         WheelRadiiRangeData(wheel_min_radius=14, wheel_max_radius=20))
#     assert wheel_radii_range.wheel_min_radius == 14
#     assert wheel_radii_range.wheel_max_radius == 20
#     same_wheel_radii_range = get_or_create_wheel_radii_range(fake_db, WheelRadiiRangeData(wheel_min_radius=14,
#                                                                                           wheel_max_radius=20))
#     assert wheel_radii_range.id == same_wheel_radii_range.id


def test_get_or_create_car_brand_NEW(fake_db):
    brand = CarBrand.get_or_create(fake_db, BrandData(car_brand_name="BMW"),
                                   ExternalServiceID(service_name=ServiceName.WHEEL_SIZE, external_id="bmw"))
    assert brand.car_brand_name == "BMW"
    wheel_size_brand_id = fake_db.exec(select(ExternalBrandID).where(ExternalBrandID.external_id == "bmw")).first()
    assert wheel_size_brand_id.service_name == ServiceName.WHEEL_SIZE
    same_brand = CarBrand.get_or_create(fake_db, BrandData(car_brand_name="BMW"),
                                        ExternalServiceID(service_name=ServiceName.AUTO_RIA, external_id="12"))
    assert same_brand.id == brand.id
