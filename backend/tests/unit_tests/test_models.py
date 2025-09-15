import datetime

import pytest
from backend.src.db.new_models import ExternalBrandID, ServiceName, CarBrand, WheelRadiiRange, \
    WheelWidthsRange, Car, CarModel, WheelETsRange, Announcement, ExternalModelID, AverageViews
from backend.src.type.api_data import CarBrandData, CarModelData, \
    WheelRadiiRangeData, \
    WheelWidthsRangeData, CarData, WheelETsRangeData, AnnouncementData, ExternalBrandIDData, ExternalModelIDData
from sqlmodel import select


class TestGetOrCreateInSQLModel:

    @pytest.fixture
    def test_car_brand(self, fake_db):
        car_brand = CarBrand(car_brand_name="TestCarBrand")
        fake_db.add(car_brand)
        fake_db.commit()
        fake_db.refresh(car_brand)
        return car_brand

    @pytest.fixture
    def test_car_model(self, fake_db, test_car_brand):
        car_model = CarModel(car_brand=test_car_brand, car_model_name="TestCarModel")
        fake_db.add(car_model)
        fake_db.commit()
        fake_db.refresh(car_model)
        return car_model

    @pytest.fixture
    def test_wheel_radii_range(self, fake_db):
        return WheelRadiiRange.get_or_create(fake_db, WheelRadiiRangeData(wheel_min_radius=15, wheel_max_radius=22))

    @pytest.fixture
    def test_wheel_widths_range(self, fake_db):
        return WheelWidthsRange.get_or_create(fake_db, WheelWidthsRangeData(wheel_min_width=5, wheel_max_width=9))

    @pytest.fixture
    def test_wheel_ets_range(self, fake_db):
        return WheelETsRange.get_or_create(fake_db, WheelETsRangeData(wheel_min_et=25, wheel_max_et=35))

    @pytest.fixture
    def test_car(self,
                 fake_db,
                 test_car_brand,
                 test_car_model,
                 test_wheel_ets_range,
                 test_wheel_widths_range,
                 test_wheel_radii_range):
        return Car.get_or_create(fake_db, CarData(car_model=test_car_model,
                                                  year_of_issue=2029,
                                                  wheel_radii_range=test_wheel_radii_range,
                                                  wheel_widths_range=test_wheel_widths_range,
                                                  wheel_ets_range=test_wheel_ets_range,
                                                  wheel_pcd="5x112"))

    @pytest.fixture
    def test_car_2(self,
                   fake_db,
                   test_car_brand,
                   test_car_model,
                   test_wheel_ets_range,
                   test_wheel_widths_range,
                   test_wheel_radii_range):
        return Car.get_or_create(fake_db, CarData(car_model=test_car_model,
                                                  year_of_issue=2030,
                                                  wheel_radii_range=test_wheel_radii_range,
                                                  wheel_widths_range=test_wheel_widths_range,
                                                  wheel_ets_range=test_wheel_ets_range,
                                                  wheel_pcd="5x112"))

    def test_get_or_create_wheel_radii_range(self, fake_db):
        wheel_radii_range = WheelRadiiRange.get_or_create(fake_db,
                                                          WheelRadiiRangeData(wheel_min_radius=14, wheel_max_radius=20))
        assert wheel_radii_range.wheel_min_radius == 14
        assert wheel_radii_range.wheel_max_radius == 20
        same_wheel_radii_range = WheelRadiiRange.get_or_create(fake_db, WheelRadiiRangeData(wheel_min_radius=14,
                                                                                            wheel_max_radius=20))
        assert wheel_radii_range.id == same_wheel_radii_range.id
        another_wheel_radii_range = WheelRadiiRange.get_or_create(fake_db, WheelRadiiRangeData(wheel_min_radius=15,
                                                                                               wheel_max_radius=20))
        assert wheel_radii_range.id != another_wheel_radii_range.id

    def test_get_or_create_wheel_widths_range(self, fake_db):
        wheel_widths_range = WheelWidthsRange.get_or_create(fake_db,
                                                            WheelWidthsRangeData(wheel_min_width=14,
                                                                                 wheel_max_width=20))
        assert wheel_widths_range.wheel_min_width == 14
        assert wheel_widths_range.wheel_max_width == 20
        same_wheel_radii_range = WheelWidthsRange.get_or_create(fake_db,
                                                                WheelWidthsRangeData(wheel_min_width=14,
                                                                                     wheel_max_width=20))
        assert wheel_widths_range.id == same_wheel_radii_range.id
        another_wheel_radii_range = WheelWidthsRange.get_or_create(fake_db, WheelWidthsRangeData(wheel_min_width=7,
                                                                                                 wheel_max_width=10))
        assert wheel_widths_range.id != another_wheel_radii_range.id

    def test_get_or_create_car_brand(self, fake_db):
        car_brand_bmw = CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="BMW"))
        assert car_brand_bmw.car_brand_name == "BMW"
        same_car_brand_bmw = CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="BMW"))
        assert same_car_brand_bmw.id == car_brand_bmw.id
        car_brand_kia = CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="Kia"))
        assert car_brand_bmw.id != car_brand_kia.id

    def test_get_or_create_car_model(self, fake_db):
        car_brand_bmw = CarBrand.get_or_create(fake_db, CarBrandData(car_brand_name="BMW"))
        car_model_i3 = CarModel.get_or_create(fake_db, CarModelData(car_brand=car_brand_bmw, car_model_name="i3"))
        assert car_model_i3.car_model_name == "i3"
        same_model_i3 = CarModel.get_or_create(fake_db, CarModelData(car_brand=car_brand_bmw, car_model_name="i3"))
        assert car_model_i3.id == same_model_i3.id
        assert car_model_i3.car_brand == same_model_i3.car_brand
        another_car_model_corolla = CarModel.get_or_create(fake_db,
                                                           CarModelData(car_brand=CarBrand(car_brand_name="Toyota"),
                                                                        car_model_name="Corolla"))
        assert car_model_i3.id != another_car_model_corolla.id
        assert another_car_model_corolla.car_brand.car_brand_name == "Toyota"

    def test_get_or_create_car(self, fake_db, test_car_model,
                               test_wheel_ets_range,
                               test_wheel_radii_range,
                               test_wheel_widths_range):
        year_of_issue = 1998
        wheel_pcd = "5x114"
        car = Car.get_or_create(fake_db, CarData(car_model=test_car_model,
                                                 year_of_issue=year_of_issue,
                                                 wheel_radii_range=test_wheel_radii_range,
                                                 wheel_widths_range=test_wheel_widths_range,
                                                 wheel_ets_range=test_wheel_ets_range,
                                                 wheel_pcd=wheel_pcd))
        assert car.car_model == test_car_model
        assert car.year_of_issue == year_of_issue
        assert car.wheel_pcd == wheel_pcd
        assert car.wheel_radii_range == test_wheel_radii_range
        assert car.wheel_widths_range == test_wheel_widths_range
        assert car.wheel_ets_range == test_wheel_ets_range
        same_car = Car.get_or_create(fake_db, CarData(car_model=test_car_model,
                                                      year_of_issue=year_of_issue,
                                                      wheel_radii_range=test_wheel_radii_range,
                                                      wheel_widths_range=test_wheel_widths_range,
                                                      wheel_ets_range=test_wheel_ets_range,
                                                      wheel_pcd=wheel_pcd))
        assert same_car == car
        another_car = Car.get_or_create(fake_db, CarData(car_model=test_car_model,
                                                         year_of_issue=year_of_issue + 10,
                                                         wheel_radii_range=test_wheel_radii_range,
                                                         wheel_widths_range=test_wheel_widths_range,
                                                         wheel_ets_range=test_wheel_ets_range,
                                                         wheel_pcd=wheel_pcd))
        assert another_car != car

    def test_get_or_create_announcement(self, fake_db, test_car, test_car_2):
        example_car_race = 5000
        example_creation_date = datetime.datetime.now()
        example_page_url = "https://example.com"
        example_external_id = 195154
        announcement = Announcement.get_or_create(fake_db, AnnouncementData(
            car=test_car,
            is_new=False,
            car_race=example_car_race,
            announcement_created_at=example_creation_date,
            announcement_page_url=example_page_url,
            external_announcement_id=example_external_id
        ))
        assert announcement.car == test_car
        assert announcement.is_new == False
        assert announcement.car_race == example_car_race
        assert announcement.announcement_created_at == example_creation_date
        assert announcement.announcement_page_url == example_page_url
        assert announcement.external_announcement_id == example_external_id
        same_announcement = Announcement.get_or_create(fake_db, AnnouncementData(
            car=test_car,
            is_new=False,
            car_race=example_car_race,
            announcement_created_at=example_creation_date,
            announcement_page_url=example_page_url,
            external_announcement_id=example_external_id
        ))
        assert announcement == same_announcement
        same_id_announcement_with_another_data = Announcement.get_or_create(fake_db, AnnouncementData(
            car=test_car_2,
            is_new=False,
            car_race=example_car_race,
            announcement_created_at=example_creation_date,
            announcement_page_url=example_page_url,
            external_announcement_id=example_external_id
        ))
        assert same_id_announcement_with_another_data.external_announcement_id == announcement.external_announcement_id
        assert same_id_announcement_with_another_data.car == test_car_2
        another_announcement = Announcement.get_or_create(fake_db, AnnouncementData(
            car=test_car,
            is_new=False,
            car_race=example_car_race,
            announcement_created_at=example_creation_date,
            announcement_page_url=example_page_url,
            external_announcement_id=example_external_id + 1
        ))
        assert another_announcement != announcement

    def test_get_or_create_external_brand_id(self,
                                             fake_db,
                                             test_car_brand):
        wheel_size_brand_id = ExternalBrandID.get_or_create(fake_db, ExternalBrandIDData(car_brand=test_car_brand,
                                                                                         service_name=ServiceName.WHEEL_SIZE,
                                                                                         external_id="test_car_brand"))
        assert wheel_size_brand_id.id is not None
        assert wheel_size_brand_id.car_brand is not None
        same_wheel_size_id = ExternalBrandID.get_or_create(fake_db, ExternalBrandIDData(
            car_brand=test_car_brand, service_name=ServiceName.WHEEL_SIZE, external_id="test_car_brand"))
        assert wheel_size_brand_id == same_wheel_size_id
        auto_ria_brand_id = ExternalBrandID.get_or_create(fake_db, ExternalBrandIDData(car_brand=test_car_brand,
                                                                                       service_name=ServiceName.AUTO_RIA,
                                                                                       external_id="12"))
        assert auto_ria_brand_id.service_name == ServiceName.AUTO_RIA
        assert auto_ria_brand_id.car_brand == test_car_brand
        another_wheel_size_brand_id = ExternalBrandID.get_or_create(fake_db,
                                                                    ExternalBrandIDData(car_brand=test_car_brand,
                                                                                        service_name=ServiceName.WHEEL_SIZE,
                                                                                        external_id="test_car_brand_2"))
        assert wheel_size_brand_id == another_wheel_size_brand_id

    def test_get_or_create_external_model_id(self,
                                             fake_db,
                                             test_car_model):
        wheel_size_model_id = ExternalModelID.get_or_create(fake_db, ExternalModelIDData(car_model=test_car_model,
                                                                                         service_name=ServiceName.WHEEL_SIZE,
                                                                                         external_id="test_car_brand"))
        assert wheel_size_model_id.id is not None
        assert wheel_size_model_id.car_model is not None
        same_wheel_size_id = ExternalModelID.get_or_create(fake_db, ExternalModelIDData(
            car_model=test_car_model, service_name=ServiceName.WHEEL_SIZE, external_id="test_car_brand"))
        assert wheel_size_model_id == same_wheel_size_id
        auto_ria_brand_id = ExternalModelID.get_or_create(fake_db, ExternalModelIDData(car_model=test_car_model,
                                                                                       service_name=ServiceName.AUTO_RIA,
                                                                                       external_id="12"))
        assert auto_ria_brand_id.service_name == ServiceName.AUTO_RIA
        assert auto_ria_brand_id.car_model == test_car_model
        another_wheel_size_brand_id = ExternalModelID.get_or_create(fake_db,
                                                                    ExternalModelIDData(car_model=test_car_model,
                                                                                        service_name=ServiceName.WHEEL_SIZE,
                                                                                        external_id="test_car_brand_2"))
        assert wheel_size_model_id == another_wheel_size_brand_id

    def test_get_or_create_actual_car_activity(self,
                                               fake_db,
                                               test_car):
        pass

# def test_get_or_create_car_NEW(fake_db):
#
#     car = Car.get_or_create(fake_db, CarData(car_brand_name="BMW",))
