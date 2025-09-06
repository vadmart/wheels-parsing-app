import datetime
from decimal import Decimal

from ollama import AsyncClient
import asyncio

client = AsyncClient(
    host="http://host.docker.internal:11434"
)


def add(a: int, b: int):
    return a + b


ACTUAL_CAR_ACTIVITIES = [
    {'wheel_pcd': '5x114.3', 'wheel_min_radius': 15.0, 'wheel_max_radius': 17.0, 'wheel_min_et': 43.0,
     'wheel_max_et': 49.0, 'average_views': 163, 'max_views': 1594.0},
    {'wheel_pcd': '4x114.3', 'wheel_min_radius': 13.0, 'wheel_max_radius': 13.0, 'wheel_min_et': 53.0,
     'wheel_max_et': 53.0, 'average_views': 184, 'max_views': 254.0},
    {'wheel_pcd': '5x114.3', 'wheel_min_radius': 17.0, 'wheel_max_radius': 20.0, 'wheel_min_et': 43.5,
     'wheel_max_et': 54.0, 'average_views': 300, 'max_views': 979.0},
    {'wheel_pcd': '5x108', 'wheel_min_radius': 15.0, 'wheel_max_radius': 18.0, 'wheel_min_et': 46.0,
     'wheel_max_et': 52.5, 'average_views': 1753, 'max_views': 1753.0},
    {'wheel_pcd': '5x130', 'wheel_min_radius': 18.0, 'wheel_max_radius': 21.0, 'wheel_min_et': 53.0,
     'wheel_max_et': 59.0, 'average_views': 249, 'max_views': 249.0},
    {'wheel_pcd': '6x139.7', 'wheel_min_radius': 18.0, 'wheel_max_radius': 22.0, 'wheel_min_et': 50.0,
     'wheel_max_et': 60.0, 'average_views': 0, 'max_views': 0.0},
    {'wheel_pcd': '5x115', 'wheel_min_radius': 17.0, 'wheel_max_radius': 19.0, 'wheel_min_et': 42.0,
     'wheel_max_et': 52.0, 'average_views': 144, 'max_views': 373.0},
    {'wheel_pcd': '5x120', 'wheel_min_radius': 18.0, 'wheel_max_radius': 19.0, 'wheel_min_et': 45.0,
     'wheel_max_et': 52.0, 'average_views': 214, 'max_views': 214.0},
    {'wheel_pcd': '5x120', 'wheel_min_radius': 17.0, 'wheel_max_radius': 21.0, 'wheel_min_et': 32.0,
     'wheel_max_et': 51.0, 'average_views': 662, 'max_views': 712.0},
    {'wheel_pcd': '4x100', 'wheel_min_radius': 14.0, 'wheel_max_radius': 15.0, 'wheel_min_et': 36.0,
     'wheel_max_et': 36.0, 'average_views': 87, 'max_views': 87.0},
    {'wheel_pcd': '4x100', 'wheel_min_radius': 14.0, 'wheel_max_radius': 16.0, 'wheel_min_et': 40.0,
     'wheel_max_et': 45.0, 'average_views': 314, 'max_views': 381.0},
    {'wheel_pcd': '5x98', 'wheel_min_radius': 17.0, 'wheel_max_radius': 18.0, 'wheel_min_et': 32.0,
     'wheel_max_et': 35.0, 'average_views': 608, 'max_views': 608.0},
    {'wheel_pcd': '5x114.3', 'wheel_min_radius': 16.0, 'wheel_max_radius': 18.0, 'wheel_min_et': 40.0,
     'wheel_max_et': 47.0, 'average_views': 509, 'max_views': 610.0},
    {'wheel_pcd': '5x114.3', 'wheel_min_radius': 18.0, 'wheel_max_radius': 20.0, 'wheel_min_et': 50.0,
     'wheel_max_et': 50.0, 'average_views': 298, 'max_views': 577.0},
    {'wheel_pcd': '5x115', 'wheel_min_radius': 16.0, 'wheel_max_radius': 19.0, 'wheel_min_et': 45.0,
     'wheel_max_et': 46.0, 'average_views': 715, 'max_views': 2164.0}]



async def chat():
    response = await client.chat(model="qwen3:8b",
                                 messages=[{"role": "user",
                                            "content": f"""Ты получишь JSON-данные, содержащие параметры дисков и среднее
                                            кол-во просмотров объявлений с автомобилями, имеющими такие параметры, причем записи
                                            отгрупированы по диапазонам радиусов дисков. Твоя задача – составить план закупок
                                            по параметрам дисков на основе кол-ва просмотров. {ACTUAL_CAR_ACTIVITIES}"""}])
    with open("../../report.md", "w") as file:
        file.write(response.message.content)


asyncio.run(chat())
