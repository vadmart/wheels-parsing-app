from typing import TypedDict


class CarModelRedis(TypedDict):
    name: str
    value: str


class CarBrandRedis(TypedDict):
    name: str
    value: str
    models: list[CarModelRedis]
