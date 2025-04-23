import pytest
from sqlalchemy.exc import ProgrammingError, OperationalError
from sqlalchemy.orm import Session
import psycopg
from backend.src.db.database import engine
from backend.app import config as c
from backend.src.tests.db import settings

settings.init()
POSTGRES_DB = f"{c.POSTGRES_DB}_test"
settings.db_url = f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/{POSTGRES_DB}"


# SessionLocal = sessionmaker(bind=)

def db_prep():
    print("dropping the old test db...")
    conn = engine.connect()
    try:
        conn = conn.execution_options(autocommit=False)
        conn.rollback()
        conn.execute(f"DROP DATABASE ?", (POSTGRES_DB,))
    except ProgrammingError:
        print("couldn't drop a DB, probably does not exist...")
        conn.rollback()
    except OperationalError:
        print("could not drop database because it’s being accessed by other users (psql prompt open?)")
        conn.rollback()
    print("creating new test db...")
    conn.execute(f"CREATE DATABASE ?", (POSTGRES_DB,))
    try:
        conn.execute("CREATE USER ? WITH ENCRYPTED PASSWORD ?", (c.POSTGRES_USER, c.POSTGRES_PASSWORD))
    except:
        print("User already exists...")
        conn.execute(f"grant all privileges on database ? to ?", (POSTGRES_DB, c.POSTGRES_USER))
    conn.close()
    print("test db created!")

@pytest.fixture(scope="session", autouse=True)
def fake_db():
    db_prep()
    print("Init new db with objects...")
    from backend.src.db.models import Base
    from backend.src.tests.db.database import SessionLocal
    Base.metadata.create_all(engine)
    database = SessionLocal()
    try:
        yield database
    finally:
        database.close()


def test_manipulating_data_with_multiple_sessions():
    for _ in range(2):
        pass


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
