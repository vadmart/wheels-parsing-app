from datetime import datetime
from typing import TypedDict, NotRequired


class SearchedAutoData(TypedDict):
    id: str
    type: bool

class WheelsData(TypedDict):
    min_radius: float
    max_radius: float
    min_et: float
    max_et: float
    min_width: float
    max_width: float
    pcd: str


class CarData(TypedDict):
    car_id: int
    price: int
    is_new: bool
    make: str
    model: str
    year: int
    race_int: NotRequired[int]
    announcement_created_at: datetime
    car_page_url: str
    wheels_data: WheelsData | None
    views_amount: NotRequired[int]
