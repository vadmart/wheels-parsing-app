from sqlalchemy import create_engine
from backend.app import config as c

engine = create_engine(f"postgresql+psycopg://{c.POSTGRES_USER}:IdJmVqWu1kcaon4m24te@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/{c.POSTGRES_DB}")