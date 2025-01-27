from backend import config
from backend.auto_ria.helpers.api import auto_ria_fetch_json_response_data
from backend.config import MARKS_AND_IDS
from backend.helpers.redis.api import get_cars, set_cars


def parse_brands_and_models() -> None:
    redis_obj = get_cars()
    for brand in MARKS_AND_IDS.keys():
        if brand not in redis_obj:
            brand_id = MARKS_AND_IDS[brand]
            models = auto_ria_fetch_json_response_data(
                f"https://developers.ria.com/auto/categories/1/marks/{brand_id}/models?api_key={config.AUTO_RIA_API_KEY}")
            if models:
                brand_data = {"id": brand_id, "models": {}}
                for model in models:
                    brand_data["models"][model["name"]] = model["value"]
                redis_obj[brand] = brand_data
                config.red.json().set("car:models", "$", redis_obj)
            else:
                break



# def convert_car_data(cars: dict):
#     res = []
#     for brand_name in cars.keys():
#         brand_data = {"name": brand_name, "value": cars[brand_name]["id"]}
#         models = cars[brand_name]["models"]
#         brand_models = []
#         for model in models.keys():
#             model_data = {"name": model, "value": models[model]}
#             brand_models.append(model_data)
#         brand_data["models"] = brand_models
#         res.append(brand_data)
#     return res
#
# def get_converted_car_data():
#     cars = get_cars()
#     return convert_car_data(cars)



if __name__ == "__main__":
    pass
    # res = get_converted_car_data()
    # config.red.json().set("cars:models", "$", res)
    # parse_brands_and_models()
