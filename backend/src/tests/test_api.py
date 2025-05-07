import logging
import time

from sqlalchemy import select
from sqlalchemy.orm import Session
from backend.app import parser, main, celery_app
from backend.src.tests.db import settings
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


def test_start_parsing(fake_db, monkeypatch):
    monkeypatch.setattr(parser, "start_parser", mockreturn)
    client = TestClient(main.app)
    response = client.post("start-parsing", json=[{"brand_id":3988,"model_id":44193,"start_page":3,"end_page":5},{"brand_id": 3988, "model_id":22,"start_page":2,"end_page":3}])
    time.sleep(2)
    wwr_select_stmt = select(WheelWidthRange).where(WheelWidthRange.wheel_min_width == 6 and WheelWidthRange.wheel_max_width == 7.5)
    wwr = fake_db.scalar(wwr_select_stmt)
    print(wwr)
    assert wwr


