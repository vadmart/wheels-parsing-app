from sqlalchemy import create_engine

from backend.src import config as c

POSTGRES_DB = f"{c.POSTGRES_DB}_test"
db_url = f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/{POSTGRES_DB}"
test_engine = create_engine(db_url)
