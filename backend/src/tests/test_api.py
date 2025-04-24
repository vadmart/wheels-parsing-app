import logging
from sqlalchemy.orm import Session
from backend.app import parser, main
from fastapi.testclient import TestClient

logger = logging.getLogger(__name__)

def test_start_parsing(fake_db, monkeypatch):
    def mockreturn(ses: Session,
                 start_page: int = 1,
                 end_page: int = 1,
                 count: int = 100,
                 car_brand_id: int = None,
                 car_model_id: int = None):
        print("Session active:", ses.is_active)
    monkeypatch.setattr(parser, "start_parser", mockreturn)
    client = TestClient(main.app)
    response = client.post("start-parsing", json=[{"brand_id":3988,"model_id":44193,"start_page":3,"end_page":5},{"brand_id": 3988, "model_id":22,"start_page":2,"end_page":3}])
    print(response.content)
    assert response.status_code == 200
