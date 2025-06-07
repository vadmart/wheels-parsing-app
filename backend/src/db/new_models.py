from datetime import datetime
from email.policy import default

from billiard.pool import READY
from sqlalchemy.orm import Mapped, Relationship
from sqlmodel import SQLModel, Field


class WheelRadiusesRange(SQLModel, table=True):
    # __tablename__ = "wheel_radiuses_range"

    wheel_radiuses_range_id: int | None = Field(default=None, primary_key=True)
    wheel_min_radius: float
    wheel_max_radius: float
    cars: list["Car"] = Relationship(back_populates="wheel_radiuses_range")


class WheelETRange(SQLModel, table=True):
    # __tablename__ = "wheel_et_range"

    wheel_et_range_id: int | None = Field(default=None, primary_key=True)
    wheel_min_et: float
    wheel_max_et: float
    cars: list["Car"] = Relationship(back_populates="wheel_et_range")


class WheelWidthRange(SQLModel, table=True):
    # __tablename__ = "wheel_width_range"

    wheel_width_range_id: int | None = Field(default=None, primary_key=True)
    wheel_min_width: float
    wheel_max_width: float
    cars: list["Car"] = Relationship(back_populates="wheel_width_range")


class Car(SQLModel, table=True):
    car_id: int | None = Field(default=None, primary_key=True)
    car_brand: str
    car_model: str
    year_of_issue: int
    wheel_radiuses_range_id: int | None = Field(default=None, foreign_key="wheel_radiuses_range.wheel_radiuses_range_id")
    wheel_radiuses_range: WheelRadiusesRange | None = Relationship(back_populates="cars")
    wheel_et_range_id: int | None = Field(default=None, foreign_key="wheel_et_range.wheel_et_range_id")
    wheel_et_range: WheelETRange | None = Relationship(back_populates="cars")
    wheel_width_range_id: int | None = Field(default=None, foreign_key="wheel_width_range.wheel_width_range_id")
    wheel_width_range: WheelWidthRange = Relationship(back_populates="cars")
    wheel_pcd: str
    announcements: list["Announcement"] = Relationship(back_populates="car")
    # actual_car_activities: Mapped[List["ActualCarActivity"]]


class Announcement(SQLModel, table=True):
    announcement_id: int | None = Field(default=None, primary_key=True)
    car_id: int | None = Field(default=None, foreign_key="car.car_id")
    car: Car | None = Relationship(back_populates="announcements")
    is_new: bool
    race: int
    announcement_created_at: datetime
    announcement_page_url: str
    car_activities: list["ActualCarActivity"] = Relationship(back_populates="announcement")



class ActualCarActivity(SQLModel, table=True):
    # __tablename__ = "actual_car_activity"

    activity_id: int | None = Field(default=None, primary_key=True)
    announcement_id: int | None = Field(default=None, foreign_key="announcement.announcement_id")
    announcement: Announcement | None = Relationship(back_populates="car_activities")
    fact_created_at: datetime = Field(default_factory=datetime.now)
    favorites_amount: Mapped[int]
    views_amount: Mapped[int]
    price: Mapped[int]