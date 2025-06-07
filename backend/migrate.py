from backend.src.db.models import Car, ActualCarActivity, WheelETRange, WheelRadiusesRange, WheelWidthRange, CarsModels
from backend.src.db import new_models
from sqlmodel import create_engine, SQLModel
from backend.src import config as c
from backend.src.tests.db.database import engine

new_engine = create_engine(f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/new_wheels")
SQLModel.metadata.create_all(engine)

def nih(): pass

