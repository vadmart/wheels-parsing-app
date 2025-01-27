from backend import config
from backend.auto_ria.helpers.api import auto_ria_fetch_json_response_data


def parse_brands_and_models() -> None:
    result = []
    brands = auto_ria_fetch_json_response_data(
        f"https://developers.ria.com/auto/categories/1/marks?api_key={config.AUTO_RIA_API_KEY}")
    if not brands:
        return
    for i in range(len(brands)):
        models = auto_ria_fetch_json_response_data(
            f"https://developers.ria.com/auto/categories/1/marks/{brands[i]['value']}/models?api_key={config.AUTO_RIA_API_KEY}")
        buf = brands[i].copy()
        if models:
            buf["models"] = models
            result.append(buf)
        else:
            for j in range(i, len(brands)):
                buf["models"] = []
                result.append(buf)
            break
    config.red.json().set("car:models", "$", result)

if __name__ == "__main__":
    parse_brands_and_models()
