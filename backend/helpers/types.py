from pydantic import BaseModel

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

