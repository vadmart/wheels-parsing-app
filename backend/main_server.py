from fastapi import FastAPI, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.models import Car, engine
from typing import Annotated

app = FastAPI()


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


@app.get("/cars")
def get_cars(session: SessionDep):
    cars_stmt = select(Car)
    return session.scalars(cars_stmt).all()
