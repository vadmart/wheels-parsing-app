from datetime import datetime

from pydantic import BaseModel, Field
from typing import Optional


class WheelETRangeType(BaseModel):
    wheel_min_et: float
    wheel_max_et: float


class WheelRadiusesRangeType(BaseModel):
    wheel_min_radius: float
    wheel_max_radius: float


class WheelWidthRangeType(BaseModel):
    wheel_min_width: float
    wheel_max_width: float


class CarType(BaseModel):
    car_id: int
    car_brand: str
    car_model: str
    year_of_issue: int
    wheel_pcd: str
    wheel_et_range: WheelETRangeType
    wheel_radiuses_range: WheelRadiusesRangeType
    wheel_width_range: WheelWidthRangeType
    race: int


class ActualCarActivityType(BaseModel):
    activity_id: int


class CarActivityFilters(BaseModel):
    min_announcement_date: datetime | None = Field(
        None, description="Filter for announcements created on or **after** this ISO date."
    )
    max_announcement_date: datetime | None = Field(
        None, description="Filter for announcements created on or **before** this ISO date."
    )
    wheel_pcd: str | None = Field(None, description="Filter for wheels with this PCD")
    wheel_min_et: float | None = Field(None, description="Filter for wheels with the same or less ET")
    wheel_max_et: float | None = Field(None, description="Filter for wheels with the same or larger ET")
    wheel_min_radius: float | None = Field(None, description="Filter for wheels with the same or less radius")
    wheel_max_radius: float | None = Field(None, description="Filter for wheels with the same or larger radius")
    wheel_min_width: float | None = Field(None, description="Filter for wheels with the same or less width")
    wheel_max_width: float | None = Field(None, description="Filter for wheels with the same or larger width")
    car_brand_name: str | None = Field(None, description="Car brand (e.g., 'Toyota', 'BMW').")
    min_price: int | None = Field(None, description="Min price for cars.")
    max_price: int | None = Field(None, description="Max price for cars.")
