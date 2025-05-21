import copy
import backend.src.config as config
import backend.src.auto_ria.helpers.api
import backend.src.auto_brands_and_models_parser

from backend.src.auto_brands_and_models_parser import parse_brands_and_models


def test_parse_brands_and_models(monkeypatch):
    mock_brands = [
        {"value": 1, "name": "BrandA"},
        {"value": 2, "name": "BrandB"},
        {"value": 3, "name": "BrandC"},
        {"value": 4, "name": "BrandD"}
    ]
    mock_models_brand_a = [{"value": 101, "name": "ModelA1"}, {"value": 102, "name": "ModelA2"}]
    mock_models_brand_b = [{"value": 201, "name": "ModelB1"}]

    def mock_get(url: str, params: dict = None):
        if "categories/1/marks" in url and not "models" in url:
            return copy.copy(mock_brands)
        elif "categories/1/marks/1/models" in url:
            return copy.copy(mock_models_brand_a)
        elif "categories/1/marks/2/models" in url:
            return copy.copy(mock_models_brand_b)
        return None

    monkeypatch.setattr(backend.src.auto_brands_and_models_parser, "auto_ria_fetch_json_response_data", mock_get)
    monkeypatch.setattr(config, "AUTO_RIA_API_KEY", "test_key")

    assert config.AUTO_RIA_API_KEY == "test_key"
    assert backend.app.parser.auto_ria_fetch_json_response_data == mock_get
    parse_brands_and_models()

    assert config.red.json().get("test:car:models") == [
        {'models': [{'name': 'ModelA1', 'value': 101}, {'name': 'ModelA2', 'value': 102}], 'name': 'BrandA',
         'value': 1}, {'models': [{'name': 'ModelB1', 'value': 201}], 'name': 'BrandB', 'value': 2},
        {'models': [], 'name': 'BrandC', 'value': 3}, {'models': [], 'name': 'BrandD', 'value': 4}]
    config.red.json().delete("test:car:models")
    assert config.red.json().get("test:car:models") is None
