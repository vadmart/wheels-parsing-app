from backend.config import red
from backend.types.redis_data import CarBrandRedis

CARS_MODELS_PATH = "cars:models"

def get_cars() -> dict | None:
    return red.json().get(CARS_MODELS_PATH)

def set_cars(cars: dict) -> str | None:
    return red.json().set(CARS_MODELS_PATH, "$", cars)


if __name__ == "__main__":
    print(get_cars())