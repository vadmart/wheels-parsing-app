from sqlalchemy.orm import Session

from backend.src.db import engine


def get_session():
    with Session(engine) as s:
        yield s