from backend import config
from backend.auto_ria.helpers.api import auto_ria_fetch_json_response_data
from backend.config import MARKS_AND_IDS
from backend.helpers.redis.api import get_cars, set_cars
from backend.type.redis_data import CarBrandRedis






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
    parse_brands_and_models()
    # res = get_converted_car_data()
    # config.red.json().set("cars:models", "$", res)
    # parse_brands_and_models()
