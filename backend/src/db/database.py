from fastapi import Depends
from sqlalchemy.orm import sessionmaker, Session

from sqlalchemy import create_engine
from typing import Annotated

from backend.src import config as c

engine = create_engine(f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/{c.POSTGRES_DB}")

SessionFactory = sessionmaker(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]