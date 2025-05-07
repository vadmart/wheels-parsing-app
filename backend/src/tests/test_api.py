import logging
import time

from celery.bin.celery import celery
from sqlalchemy import select
from sqlalchemy.orm import Session
from backend.app import parser, main, celery_app
from fastapi.testclient import TestClient
from backend.src.db.models import WheelRadiusesRange, WheelWidthRange, WheelETRange
from backend.src.tests.db.settings import test_engine

logger = logging.getLogger(__name__)


@celery_app.app.task
def mockreturn(start_page: int = 1,
               end_page: int = 1,
               count: int = 100,
               car_brand_id: int = None,
               car_model_id: int = None):
    with Session(test_engine) as ses:
        wrr = WheelRadiusesRange.get_or_create(ses, wheel_min_radius=15, wheel_max_radius=18)
        wer = WheelETRange.get_or_create(ses, wheel_min_et=10, wheel_max_et=25)
        wwr = WheelWidthRange.get_or_create(ses, wheel_min_width=6, wheel_max_width=7.5)


@celery_app.app.task
def mock_complex_task(start_page: int = 1,
                      end_page: int = 1,
                      count: int = 100,
                      car_brand_id: int = None,
                      car_model_id: int = None):
    for i in range(1, 11):
        print(f"Number: {i}")
        time.sleep(1)


def test_start_parsing(fake_db, monkeypatch):
    monkeypatch.setattr(parser, "start_parser", mockreturn)
    client = TestClient(main.app)
    response = client.post("start-parsing", json=[{"brand_id": 3988, "model_id": 44193, "start_page": 3, "end_page": 5},
                                                  {"brand_id": 3988, "model_id": 22, "start_page": 2, "end_page": 3}])
    time.sleep(2)
    wwr_select_stmt = select(WheelWidthRange).where(
        WheelWidthRange.wheel_min_width == 6 and WheelWidthRange.wheel_max_width == 7.5)
    wwr = fake_db.scalar(wwr_select_stmt)
    print(wwr)
    assert wwr


def test_get_parser_tasks(fake_db, monkeypatch):
    monkeypatch.setattr(parser, "start_parser", mock_complex_task)
    test_car_data = [{
        "brand_id": 3,
        "brand_name": "Alfa Romeo",
        "model_id": 1959,
        "model_name": "159",
        "start_page": 1,
        "end_page": 1
    },
        {
            "brand_id": 1540,
            "brand_name": "Baw",
            "model_id": 0,
            "model_name": "",
            "start_page": 1,
            "end_page": 1
        }
    ]
    client = TestClient(main.app)
    response = client.post("start-parsing", json=test_car_data)
    tasks = response.json()
    tasks_ids = []
    for task, test_car_data_piece in zip(tasks, test_car_data):
        task_id = task.get("task_id")
        assert task_id is not None
        tasks_ids.append(task_id)
        for k in test_car_data_piece:
            assert task.get(k) is not None
    time.sleep(3)
    celery_app.app.control.revoke(tasks_ids[0], terminate=True)
