from sqlmodel import select

from backend.src.db.new_models import ExternalBrandID, ServiceName
from backend.src.db.utils import (
    get_or_create_car_brand
)
from backend.src.type.api_data import BrandData, ExternalServiceID


def test_get_or_create_car_brand(fake_db):
    brand = get_or_create_car_brand(fake_db, BrandData(car_brand_name="BMW"), ExternalServiceID(service_name=ServiceName.WHEEL_SIZE, external_id="bmw"))
    assert brand.car_brand_name == "BMW"
    external_brand_id = fake_db.exec(select(ExternalBrandID).where(ExternalBrandID.external_id == "bmw")).first()
    assert external_brand_id.service_name == ServiceName.WHEEL_SIZE
    same_brand = get_or_create_car_brand(fake_db, BrandData(car_brand_name="BMW"), ExternalServiceID(service_name=ServiceName.AUTO_RIA, external_id="12"))
    assert same_brand.car_brand_name == "BMW"
    new_external_brand_id = fake_db.exec(select(ExternalBrandID).where(ExternalBrandID.car_brand == same_brand, ExternalBrandID.service_name == ServiceName.AUTO_RIA)).first()
    assert len(new_external_brand_id) == 1
    assert new_external_brand_id.external_id == "12"
