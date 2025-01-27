from backend import config
from backend.auto_ria.helpers.api import auto_ria_fetch_json_response_data
from backend.config import red
from backend.helpers.redis.api import get_cars, set_cars


def parse_brands_and_models() -> None:
    result = []
    brands = auto_ria_fetch_json_response_data(
        f"https://developers.ria.com/auto/categories/1/marks?api_key={config.AUTO_RIA_API_KEY}")
    if not brands:
        return
    for i in range(len(brands)):
        models = auto_ria_fetch_json_response_data(
            f"https://developers.ria.com/auto/categories/1/marks/{brands[i]['value']}/models?api_key={config.AUTO_RIA_API_KEY}")
        if models:
            buf = brands[i].copy()
            buf["models"] = models
            result.append(buf)
        else:
            for j in range(i, len(brands)):
                buf = brands[j].copy()
                buf["models"] = []
                result.append(buf)
            break
    config.red.json().set("car:models", "$", result)


def convert_car_data():
    res = {}
    cars = get_cars()
    for car in cars:
        brand_name = car["name"]
        car_data = {"id": car["value"], "models": {}}
        for model in car["models"]:
            model_name = model["name"]
            car_data["models"][model_name] = model["value"]
        res[brand_name] = car_data
    return res



if __name__ == "__main__":
    print(get_cars())
