import json

import pytest
from backend.src.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

@pytest.mark.asyncio
async def test_get_text_from_ai():
    response = client.post("/v2/ai-reporter/chat",
                           json=[{"role": "user", "content": "Hello, how are you?"}])
    assert response.status_code == 200
    assert not response.content
    raw_iterator = response.aiter_text()
    async for raw_item in raw_iterator:
        message = json.loads(raw_item) # check if raw_item can be converted to a Python dict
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

