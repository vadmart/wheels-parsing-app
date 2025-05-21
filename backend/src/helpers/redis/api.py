from backend.src.config import red
from backend.src.type.redis_data import CarBrandRedis

CARS_MODELS_PATH = "cars:models"

def get_cars() -> list[CarBrandRedis] | list:
    return red.json().get(CARS_MODELS_PATH) or []

def set_cars(cars: list[CarBrandRedis]) -> str | None:
    return red.json().set(CARS_MODELS_PATH, "$", cars)


if __name__ == "__main__":
    print(get_cars())