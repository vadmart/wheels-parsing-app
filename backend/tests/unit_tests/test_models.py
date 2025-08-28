import pytest
from sqlmodel import select

from backend.src.auto_ria.helpers.api import auto_ria_search_auto, auto_ria_fetch_auto_data
from backend.src.db.new_models import ExternalBrandID, ServiceName, ExternalModelID, CarBrand, WheelRadiiRange, \
    WheelWidthsRange, Car, CarModel
from backend.src.db.utils import (
    get_or_create_car_brand, get_or_create_car_model, get_or_create_wheel_radii_range
)
from backend.src.type.api_data import CarBrandData, ExternalServiceIDData, CarModelData, WheelsData, WheelRadiiRangeData, \
    WheelWidthsRangeData, CarData


################################################# OLD TESTS #################################################
def test_get_or_create_car_brand(fake_db):
    brand = get_or_create_car_brand(fake_db, CarBrandData(car_brand_name="BMW"),
                                    ExternalServiceIDData(service_name=ServiceName.WHEEL_SIZE, external_id="bmw"))
    assert brand.car_brand_name == "BMW"
    wheel_size_brand_id = fake_db.exec(select(ExternalBrandID).where(ExternalBrandID.external_id == "bmw")).first()
    assert wheel_size_brand_id.service_name == ServiceName.WHEEL_SIZE
    same_brand = get_or_create_car_brand(fake_db, CarBrandData(car_brand_name="BMW"),
                                         ExternalServiceIDData(service_name=ServiceName.AUTO_RIA, external_id="12"))
    assert same_brand.id == brand.id


def test_get_or_create_car_model(fake_db):
    brand = get_or_create_car_brand(fake_db, CarBrandData(car_brand_name="BMW"),
                                    ExternalServiceIDData(service_name=ServiceName.WHEEL_SIZE, external_id="bmw"))
    model = get_or_create_car_model(fake_db, CarModelData(car_brand=brand, car_model_name="Prius"),
                                    ExternalServiceIDData(service_name=ServiceName.WHEEL_SIZE, external_id="prius"))
    assert model.car_model_name == "Prius"
    wheel_size_model_id = fake_db.exec(select(ExternalModelID).where(ExternalModelID.external_id == "prius")).first()
    assert wheel_size_model_id.service_name == ServiceName.WHEEL_SIZE
    same_model = get_or_create_car_model(fake_db, CarModelData(car_brand=brand, car_model_name="Prius"),
                                         ExternalServiceIDData(service_name=ServiceName.AUTO_RIA, external_id="12"))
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

class TestGetOrCreateInSQLModel:

    @pytest.fixture
    def test_car_brand(self, fake_db):
        return CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="TestCarBrand"))

    @pytest.fixture
    def test_car_model(self, fake_db, test_car_brand):
        return CarModel.get_or_create(fake_db, CarModelData(car_brand=test_car_brand, car_model_name="TestCarModel"))


    def test_get_or_create_wheel_radii_range_NEW(self, fake_db):
        wheel_radii_range = WheelRadiiRange.get_or_create(fake_db,
                                                            WheelRadiiRangeData(wheel_min_radius=14, wheel_max_radius=20))
        assert wheel_radii_range.wheel_min_radius == 14
        assert wheel_radii_range.wheel_max_radius == 20
        same_wheel_radii_range = WheelRadiiRange.get_or_create(fake_db, WheelRadiiRangeData(wheel_min_radius=14,
                                                                                              wheel_max_radius=20))
        assert wheel_radii_range.id == same_wheel_radii_range.id
        another_wheel_radii_range = WheelRadiiRange.get_or_create(fake_db, WheelRadiiRangeData(wheel_min_radius=15, wheel_max_radius=20))
        assert wheel_radii_range.id != another_wheel_radii_range.id


    def test_get_or_create_wheel_widths_range_NEW(self, fake_db):
        wheel_widths_range = WheelWidthsRange.get_or_create(fake_db,
                                                            WheelWidthsRangeData(wheel_min_width=14, wheel_max_width=20))
        assert wheel_widths_range.wheel_min_width == 14
        assert wheel_widths_range.wheel_max_width == 20
        same_wheel_radii_range = WheelWidthsRange.get_or_create(fake_db,
                                                            WheelWidthsRangeData(wheel_min_width=14, wheel_max_width=20))
        assert wheel_widths_range.id == same_wheel_radii_range.id
        another_wheel_radii_range = WheelWidthsRange.get_or_create(fake_db, WheelWidthsRangeData(wheel_min_width=7, wheel_max_width=10))
        assert wheel_widths_range.id != another_wheel_radii_range.id


    def test_get_or_create_car_brand_NEW(self, fake_db):
        car_brand_bmw = CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="BMW"))
        assert car_brand_bmw.car_brand_name == "BMW"
        same_car_brand_bmw = CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="BMW"))
        assert same_car_brand_bmw.id == car_brand_bmw.id
        car_brand_kia = CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="Kia"))
        assert car_brand_bmw.id != car_brand_kia.id


    def test_get_or_create_car_model_NEW(self, fake_db):
        car_brand_bmw = CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="BMW"))
        car_model_i3 = CarModel.get_or_create(fake_db, CarModelData(car_brand=car_brand_bmw, car_model_name="i3"))
        assert car_model_i3.car_model_name == "i3"
        same_model_i3 = CarModel.get_or_create(fake_db, CarModelData(car_brand=car_brand_bmw, car_model_name="i3"))
        assert car_model_i3.id == same_model_i3.id
        assert car_model_i3.car_brand == same_model_i3.car_brand
        another_car_model_corolla = CarModel.get_or_create(fake_db, CarModelData(car_brand=CarBrand(car_brand_name="Toyota"), car_model_name="Corolla"))
        assert car_model_i3.id != another_car_model_corolla.id
        assert another_car_model_corolla.car_brand.car_brand_name == "Toyota"

    def test_get_or_create_car_NEW(self, fake_db):
        pass


# def test_get_or_create_car_NEW(fake_db):
#
#     car = Car.get_or_create(fake_db, CarData(car_brand_name="BMW",))

