import pytest
from sqlalchemy import text, create_engine
from sqlalchemy.exc import ProgrammingError, OperationalError
from sqlalchemy.orm import Session
import psycopg
from backend.src.db.database import engine
from backend.app import config as c
from backend.src.db.models import WheelRadiusesRange, WheelWidthRange, WheelETRange
from backend.src.tests.db import settings

settings.init()
POSTGRES_DB = f"{c.POSTGRES_DB}_test"
settings.db_url = f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/{POSTGRES_DB}"


# SessionLocal = sessionmaker(bind=)

def db_prep():
    print("dropping the old test db...")
    conn = engine.connect()
    conn = conn.execution_options(isolation_level="AUTOCOMMIT")
    try:
        conn.execute(text(f"DROP DATABASE {POSTGRES_DB}"))
    except ProgrammingError:
        print("couldn't drop a DB, probably does not exist...")
        conn.rollback()
    except OperationalError:
        print("could not drop database because it’s being accessed by other users (psql prompt open?)")
        conn.rollback()
    print("creating new test db...")
    conn.execute(text(f"CREATE DATABASE {POSTGRES_DB}"))
    try:
        conn.execute(text(f"CREATE USER {c.POSTGRES_USER} WITH ENCRYPTED PASSWORD {c.POSTGRES_PASSWORD}"))
    except:
        print("User already exists...")
    conn.execute(text(f"grant all privileges on database {c.POSTGRES_DB} to {c.POSTGRES_USER}"))
    # conn.commit()
    conn.close()
    print("test db created!")

@pytest.fixture(scope="session", autouse=True)
def fake_db():
    db_prep()
    print("Init new db with objects...")
    test_engine = create_engine(settings.db_url)
    from backend.src.db import models
    from backend.src.tests.db.database import SessionLocal
    models.Base.metadata.create_all(test_engine)
    database = SessionLocal()
    try:
        yield database
    finally:
        database.close()


def test_manipulating_data_with_multiple_sessions(fake_db):
    params = [WheelRadiusesRange(wheel_min_radius=15, wheel_max_radius=20),
              WheelWidthRange(wheel_min_width=6, wheel_max_width=8),
              WheelETRange(wheel_min_et=20, wheel_max_et=45)]
    tasks = []
    for i, param in enumerate(params):
        with fake_db as session:
            tasks.append(session)
        tasks[i].add(param)
        tasks[i].commit()
        tasks[i].refresh(param)
    assert params[0].wheel_radiuses_range_id
    assert params[1].wheel_width_range_id
    assert params[2].wheel_et_range_id


        # fake_db.add()


class TestDB:

    def __init__(self):
        self.data = [{'brandId': 12, 'modelId': 350, 'status': 'new', 'startPage': 1, 'endPage': 3},
                     {'brandId': 20, 'modelId': 50, 'status': 'all', 'startPage': 1, 'endPage': 4},
                     {'brandId': 1500, 'modelId': 37546, 'status': 'all', 'startPage': 1, 'endPage': 4}]
        with psycopg.connect("dbname=") as conn:
            pass

    def add_data_to_db(self, ses: Session):
        pass

    def test_manipulating_data_with_multiple_sessions(self):
        for _ in range(2):
            pass
            # with Session(engine) as session:
            #     self.add_data_to_db(session)
