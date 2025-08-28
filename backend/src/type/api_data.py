from datetime import datetime
from typing_extensions import Optional

from pydantic import BaseModel

from backend.src.db.new_models import CarBrand, Announcement, ServiceName


class SearchedAutoData(BaseModel):
    id: str
    type: bool


class WheelRadiiRangeData(BaseModel):
    wheel_min_radius: float
    wheel_max_radius: float

class WheelWidthsRangeData(BaseModel):
    wheel_min_width: float
    wheel_max_width: float


class WheelsData(BaseModel):
    min_radius: float
    max_radius: float
    min_et: float
    max_et: float
    min_width: float
    max_width: float
    pcd: str


class CarData(BaseModel):
    make_slug: str
    make: str
    model_slug: str
    model: str
    year: int
    wheels_data: Optional[WheelsData]


class AnnouncementData(BaseModel):
    announcement_id: int
    price: int
    is_new: bool
    race_int: Optional[int] = None
    announcement_created_at: datetime
    announcement_page_url: str
    views_amount: Optional[int] = None
    car_data: CarData


class AnnouncementStatistics(BaseModel):
    views_amount: int
    favorites_amount: Optional[int] = None


class ExternalServiceIDData(BaseModel):
    service_name: ServiceName
    external_id: str


class CarBrandData(BaseModel):
    car_brand_name: str

class CarModelData(BaseModel):
    car_brand: CarBrand
    car_model_name: str
    # slug: str

class ActualCarActivityData(BaseModel):
    announcement: Announcement
    views_amount: int
    favorites_amount: int
    price: int

