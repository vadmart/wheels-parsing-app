from datetime import datetime

from typing_extensions import Optional, Self

from pydantic import BaseModel, model_validator

from backend.src.db.new_models import CarBrand, Announcement, ServiceName, CarModel, WheelRadiiRange, WheelWidthsRange, \
    WheelETsRange, Car


class SearchedAutoData(BaseModel):
    id: str
    type: bool


class WheelRadiiRangeData(BaseModel):
    wheel_min_radius: float
    wheel_max_radius: float


class WheelWidthsRangeData(BaseModel):
    wheel_min_width: float
    wheel_max_width: float


class WheelETsRangeData(BaseModel):
    wheel_min_et: float
    wheel_max_et: float


class WheelsData(BaseModel):
    min_radius: float
    max_radius: float
    min_et: float
    max_et: float
    min_width: float
    max_width: float
    pcd: str


class CarData(BaseModel):
    car_model: CarModel
    year_of_issue: int
    wheel_radii_range: WheelRadiiRange | None
    wheel_widths_range: WheelWidthsRange | None
    wheel_ets_range: WheelETsRange | None
    wheel_pcd: str | None


class AnnouncementData(BaseModel):
    external_announcement_id: int
    is_new: bool
    car_race: Optional[int] = None
    announcement_created_at: datetime
    announcement_page_url: str
    # car_data: CarData
    # views_amount: int
    car: Car


class AnnouncementStatistics(BaseModel):
    views_amount: int
    favorites_amount: Optional[int] = None


class BaseExternalServiceData(BaseModel):
    service_name: ServiceName
    external_id: str


class ExternalBrandIDData(BaseExternalServiceData):
    car_brand: CarBrand


class ExternalModelIDData(BaseExternalServiceData):
    car_model: CarModel


class CarBrandData(BaseModel):
    car_brand_name: str


class CarModelData(BaseModel):
    car_brand: CarBrand
    car_model_name: str
    # slug: str


class ActualCarActivityData(BaseModel):
    announcement: Announcement
    views_amount: int
    favorites_amount: int | None
    price: int
