from datetime import datetime

from pydantic import computed_field
from sqlalchemy import Column, Enum
from sqlmodel import SQLModel, Field

from backend.src.db.new_models import ServiceName


class CarModelPublic(SQLModel):
    car_model_name: str
    car_brand: "CarBrandPublic" = Field(exclude=True)
    external_model_id: list["ExternalModelIDPublic"] = Field(exclude=True)


class WheelETsRangePublic(SQLModel):
    wheel_min_et: float
    wheel_max_et: float


class WheelRadiiRangePublic(SQLModel):
    wheel_min_radius: float
    wheel_max_radius: float


class WheelWidthsRangePublic(SQLModel):
    wheel_min_width: float
    wheel_max_width: float


class CarPublic(SQLModel):
    car_model: CarModelPublic | None = Field(exclude=True)
    year_of_issue: int
    wheel_radii_range: WheelRadiiRangePublic | None
    wheel_ets_range: WheelETsRangePublic | None
    wheel_widths_range: WheelWidthsRangePublic | None
    wheel_pcd: str | None = Field(default=None)

    @computed_field(return_type=str | None)
    @property
    def car_brand_name(self) -> str | None:
        return self.car_model.car_brand.car_brand_name if self.car_model else None

    @computed_field(return_type=str | None)
    @property
    def car_model_name(self) -> str | None:
        return self.car_model.car_model_name if self.car_model else None


class AnnouncementPublic(SQLModel):
    car: CarPublic | None
    is_new: bool
    car_race: int | None
    announcement_created_at: datetime
    announcement_page_url: str
    external_announcement_id: int = Field(unique=True)


class ActualCarActivityPublic(SQLModel):
    announcement: AnnouncementPublic | None
    fact_created_at: datetime
    favorites_amount: int | None
    views_amount: int
    price: int


class AnnouncementForLLM(AnnouncementPublic):
    announcement_created_at: datetime = Field(exclude=True)
    announcement_page_url: str = Field(exclude=True)

class ActualCarActivityForLLM(ActualCarActivityPublic):
    announcement: AnnouncementForLLM | None


class CarModelAUTORIAPublic(CarModelPublic):

    @computed_field
    @property
    def auto_ria_id(self) -> str | None:
        external_model_id_list = list(
            filter(lambda obj: obj.service_name == ServiceName.AUTO_RIA, self.external_model_id))
        if external_model_id_list:
            return external_model_id_list[0].external_id
        return None


class CarBrandPublic(SQLModel):
    car_brand_name: str
    external_brand_id: list["ExternalBrandIDPublic"] = Field(exclude=True)


class CarBrandAUTORIAPublic(CarBrandPublic):
    cars_models: list[CarModelAUTORIAPublic]

    @computed_field
    @property
    def auto_ria_id(self) -> str | None:
        external_brand_id = list(filter(lambda obj: obj.service_name == ServiceName.AUTO_RIA, self.external_brand_id))
        if external_brand_id:
            return external_brand_id[0].external_id
        return None


class ExternalBrandIDPublic(SQLModel):
    service_name: ServiceName = Field(sa_column=Column(Enum(ServiceName)))
    external_id: str


class ExternalModelIDPublic(SQLModel):
    service_name: ServiceName = Field(sa_column=Column(Enum(ServiceName)))
    external_id: str
