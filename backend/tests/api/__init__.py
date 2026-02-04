import json
import httpx

import pytest
from backend.src.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


@pytest.fixture(scope="module")
async def async_client():
    async with httpx.AsyncClient() as client:
        yield client


@pytest.mark.asyncio
async def test_get_text_from_ai():
    response = client.post("/v2/ai-reporter/chat",
                           json=[{"role": "user", "content": "Hello, how are you?"}])
    assert response.status_code == 200
    assert not response.content
    raw_iterator = response.aiter_text()
    async for raw_item in raw_iterator:
        message = json.loads(raw_item)  # check if raw_item can be converted to a Python dict
        print(message)


@pytest.mark.asyncio
async def test_get_file_from_ai():
    response = client.post("/v2/ai-reporter/chat",
                           json=[{"role": "user", "content": "Сформируй файл с текстом: 'Привет, мир'"}])
    print(response)
    assert response.status_code == 200
    raw_iterator = response.aiter_bytes()
    async for val in raw_iterator:
        print(val)


class TestConnectToOllama:
    # test if we can connect to Ollama firstly with incorrect host, then with correct

    @pytest.mark.asyncio
    async def test_connect_to_ollama_with_incorrect_host(self):
        body = {"ollama_address": "55.55.55.55:1500"}
        response = client.post("/v2/connect-to-ollama", json=body)
        assert response.status_code == 502

    @pytest.mark.asyncio
    async def test_connect_to_ollama_with_correct_host(self):
        body = {"ollama_address": "192.168.1.165:11434"}
        response = client.post(
            "/v2/connect-to-ollama", json=body)
        assert response.status_code == 200
