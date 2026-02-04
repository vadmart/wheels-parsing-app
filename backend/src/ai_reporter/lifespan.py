from contextlib import asynccontextmanager
from fastapi import FastAPI
from backend.src.ai_reporter.gateway import OllamaGateway

# Хадкод для примера, лучше тянуть из config.py
OLLAMA_HOST = "http://host.docker.internal:11434"


@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- STARTUP ---
    gateway = OllamaGateway(host=OLLAMA_HOST)
    await gateway.establish_connection()

    # Сохраняем в state, чтобы доставать в любом месте
    app.state.ollama_gateway = gateway

    yield  # Тут сервер работает

    # --- SHUTDOWN ---
    await gateway.close()