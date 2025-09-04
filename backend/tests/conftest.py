import pytest
from sqlmodel import text, delete
from sqlalchemy.exc import ProgrammingError, OperationalError
from backend.src.db.database import engine
from backend.src import config as c
from backend.src.db import new_models
from sqlmodel import Session
from backend.tests.db.settings import POSTGRES_DB
from backend.tests.db.database import test_engine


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
    conn.execute(text(f"grant all privileges on database {POSTGRES_DB} to {c.POSTGRES_USER}"))
    # conn.commit()
    conn.close()
    print("test db created!")



@pytest.fixture(scope="module", autouse=True)
def fake_db():
    db_prep()
    print("Init new db with objects...")
    new_models.SQLModel.metadata.create_all(test_engine)
    database = Session(test_engine)
    try:
        yield database
    finally:
        database.close()

@pytest.fixture(scope="function", autouse=True)
def clear_db_after_each_test(fake_db):
    # yield
    models = [new_models.ActualCarActivity,
              new_models.Announcement,
              new_models.Car,
              new_models.CarModel,
              new_models.CarBrand,
              new_models.WheelETsRange,
              new_models.WheelWidthsRange,
              new_models.WheelRadiiRange,
              new_models.ExternalBrandID,
              new_models.ExternalModelID
              ]
    for model in models:
        fake_db.exec(delete(model))
        fake_db.commit()
