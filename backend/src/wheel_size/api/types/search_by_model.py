from typing import Optional

from pydantic import BaseModel


class TechnicalData(BaseModel):
    bolt_pattern: Optional[str]


class WheelsFrontParameters(BaseModel):
    rim_diameter: Optional[float]
    rim_width: Optional[float]
    rim_offset: Optional[float]


class WheelsRimParameters(BaseModel):
    rim_diameter: Optional[float]
    rim_width: Optional[float]
    rim_offset: Optional[float]


class WheelsData(BaseModel):
    front: WheelsFrontParameters
    rear: WheelsRimParameters


class ModelWheelsData(BaseModel):
    technical: TechnicalData
    wheels: list[WheelsData]


class SearchByModel(BaseModel):
    data: list[ModelWheelsData]