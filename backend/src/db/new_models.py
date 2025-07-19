import enum
from datetime import datetime
from typing import Iterable

from backend.src import config as c
from backend.src.db import database as prev_db
from backend.src.db import models as prev_models
import sqlalchemy.orm as prev_sql_orm
from sqlalchemy import select as prev_select
from slugify import slugify
from sqlmodel import SQLModel, Field, Relationship, create_engine, Session, select, Enum, Column, UniqueConstraint


class BaseModel(SQLModel):
    id: int | None = Field(default=None, primary_key=True)


class WheelRadiiRange(BaseModel, table=True):
    __tablename__ = "wheel_radii_range"
    __table_args__ = (UniqueConstraint("wheel_min_radius", "wheel_max_radius"),)

    wheel_min_radius: float
    wheel_max_radius: float
    cars: list["Car"] = Relationship(back_populates="wheel_radii_range")


class WheelETsRange(BaseModel, table=True):
    __tablename__ = "wheel_ets_range"
    __table_args__ = (UniqueConstraint("wheel_min_et", "wheel_max_et"),)

    wheel_min_et: float
    wheel_max_et: float
    cars: list["Car"] = Relationship(back_populates="wheel_ets_range")


class WheelWidthsRange(BaseModel, table=True):
    __tablename__ = "wheel_widths_range"
    __table_args__ = (UniqueConstraint("wheel_min_width", "wheel_max_width"),)

    wheel_min_width: float
    wheel_max_width: float
    cars: list["Car"] = Relationship(back_populates="wheel_widths_range")


class CarBrand(BaseModel, table=True):
    __tablename__ = "car_brand"

    car_brand_name: str = Field(unique=True)
    cars_models: list["CarModel"] = Relationship(back_populates="car_brand")
    external_brand_id: list["ExternalBrandID"] = Relationship(back_populates="car_brand")


class CarModel(BaseModel, table=True):
    __tablename__ = "car_model"
    __table_args__ = (UniqueConstraint("car_brand_id", "car_model_name"),)

    car_brand_id: int | None = Field(default=None, foreign_key="car_brand.id")
    car_brand: CarBrand | None = Relationship(back_populates="cars_models")
    car_model_name: str
    cars: list["Car"] = Relationship(back_populates="car_model")
    external_model_id: list["ExternalModelID"] = Relationship(back_populates="car_model")


class Car(BaseModel, table=True):
    __tablename__ = "car"
    # __table_args__ = (UniqueConstraint("car_model_id", "year_of_issue"),)

    car_model_id: int | None = Field(default=None, foreign_key="car_model.id")
    car_model: CarModel | None = Relationship(back_populates="cars")
    year_of_issue: int
    wheel_radii_range_id: int | None = Field(default=None, foreign_key="wheel_radii_range.id")
    wheel_radii_range: WheelRadiiRange | None = Relationship(back_populates="cars")
    wheel_ets_range_id: int | None = Field(default=None, foreign_key="wheel_ets_range.id")
    wheel_ets_range: WheelETsRange | None = Relationship(back_populates="cars")
    wheel_widths_range_id: int | None = Field(default=None, foreign_key="wheel_widths_range.id")
    wheel_widths_range: WheelWidthsRange = Relationship(back_populates="cars")
    wheel_pcd: str | None = Field(default=None)
    announcements: list["Announcement"] = Relationship(back_populates="car")
    # actual_car_activities: Mapped[List["ActualCarActivity"]]


class Announcement(BaseModel, table=True):
    __tablename__ = "announcement"

    car_id: int | None = Field(default=None, foreign_key="car.id")
    car: Car | None = Relationship(back_populates="announcements")
    is_new: bool
    car_race: int | None
    announcement_created_at: datetime
    announcement_page_url: str
    external_announcement_id: int = Field(unique=True)
    car_activities: list["ActualCarActivity"] = Relationship(back_populates="announcement")


class ServiceName(str, enum.Enum):
    AUTO_RIA = "auto-ria"
    WHEEL_SIZE = "wheel-size"


class ActualCarActivity(BaseModel, table=True):
    __tablename__ = "actual_car_activity"

    announcement_id: int | None = Field(default=None, foreign_key="announcement.id")
    announcement: Announcement | None = Relationship(back_populates="car_activities")
    fact_created_at: datetime = Field(default_factory=datetime.now)
    favorites_amount: int | None = Field(default=None, nullable=True)
    views_amount: int
    price: int


class ExternalBrandID(BaseModel, table=True):
    __tablename__ = "external_brand_id"
    __table_args__ = (UniqueConstraint("car_brand_id", "service_name"),)

    car_brand_id: int | None = Field(default=None, foreign_key="car_brand.id")
    car_brand: CarBrand | None = Relationship(back_populates="external_brand_id")
    service_name: ServiceName = Field(sa_column=Column(Enum(ServiceName)))
    external_id: str


class ExternalModelID(BaseModel, table=True):
    __tablename__ = "external_model_id"
    __table_args__ = (UniqueConstraint("car_model_id", "service_name"),)

    car_model_id: int | None = Field(default=None, foreign_key="car_model.id")
    car_model: CarModel | None = Relationship(back_populates="external_model_id")
    service_name: ServiceName = Field(sa_column=Column(Enum(ServiceName)))
    external_id: str


engine = create_engine(
    f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/new_wheels")

if __name__ == "__main__":
    pass
