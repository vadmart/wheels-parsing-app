from datetime import datetime
from backend.src import config as c

from backend.src.db import models
import sqlalchemy.orm as prev_sql_orm
import backend.src.db.database as prev_db
from sqlmodel import SQLModel, Field, Relationship, create_engine, Session


class BaseModel(SQLModel):
    id: int | None = Field(default=None, primary_key=True)


class WheelRadiusesRange(BaseModel, table=True):
    __tablename__ = "wheel_radiuses_range"

    wheel_min_radius: float
    wheel_max_radius: float
    cars: list["Car"] = Relationship(back_populates="wheel_radiuses_range")


class WheelETRange(BaseModel, table=True):
    __tablename__ = "wheel_et_range"

    wheel_min_et: float
    wheel_max_et: float
    cars: list["Car"] = Relationship(back_populates="wheel_et_range")


class WheelWidthRange(BaseModel, table=True):
    __tablename__ = "wheel_width_range"

    wheel_min_width: float
    wheel_max_width: float
    cars: list["Car"] = Relationship(back_populates="wheel_width_range")


class CarBrand(BaseModel, table=True):
    __tablename__ = "car_brand"

    external_car_id: int
    car_brand_name: str
    car_brand_slug: str | None
    cars_models: list["CarModel"] = Relationship(back_populates="car_brand")


class CarModel(BaseModel, table=True):
    __tablename__ = "car_model"

    car_brand_id: int | None = Field(default=None, foreign_key="car_brand.id")
    car_brand: CarBrand | None = Relationship(back_populates="cars_models")
    car_model_name: str
    car_model_slug: str | None
    external_model_id: int
    cars: list["Car"] = Relationship(back_populates="car_model")


class Car(BaseModel, table=True):
    __tablename__ = "car"

    car_model_id: int | None = Field(default=None, foreign_key="car_model.id")
    car_model: CarModel | None = Relationship(back_populates="cars")
    year_of_issue: int
    wheel_radiuses_range_id: int | None = Field(default=None, foreign_key="wheel_radiuses_range.id")
    wheel_radiuses_range: WheelRadiusesRange | None = Relationship(back_populates="cars")
    wheel_et_range_id: int | None = Field(default=None, foreign_key="wheel_et_range.id")
    wheel_et_range: WheelETRange | None = Relationship(back_populates="cars")
    wheel_width_range_id: int | None = Field(default=None, foreign_key="wheel_width_range.id")
    wheel_width_range: WheelWidthRange = Relationship(back_populates="cars")
    wheel_pcd: str
    announcements: list["Announcement"] = Relationship(back_populates="car")
    # actual_car_activities: Mapped[List["ActualCarActivity"]]


class Announcement(BaseModel, table=True):
    __tablename__ = "announcement"

    car_id: int | None = Field(default=None, foreign_key="car.id")
    car: Car | None = Relationship(back_populates="announcements")
    is_new: bool
    car_race: int | None
    announcement_created_at: datetime
    announcement_page_url: str
    external_announcement_id: int
    car_activities: list["ActualCarActivity"] = Relationship(back_populates="announcement")



class ActualCarActivity(BaseModel, table=True):
    __tablename__ = "actual_car_activity"

    announcement_id: int | None = Field(default=None, foreign_key="announcement.id")
    announcement: Announcement | None = Relationship(back_populates="car_activities")
    fact_created_at: datetime = Field(default_factory=datetime.now)
    favorites_amount: int
    views_amount: int
    price: int


engine = create_engine(f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/new_wheels")


if __name__ == "__main__":
    with prev_sql_orm.Session(prev_db.engine) as session:
        cars_models = session.query(models.CarsModels).all()
    cars_models = cars_models[0]
    with Session(engine) as session:
        for car_brand_model in cars_models.data:
            car_brand = CarBrand(car_brand_name=car_brand_model["name"], external_car_id=car_brand_model["value"])
            models = car_brand_model["models"]
            model = models[0]
            car_model = CarModel(car_model_name=model["name"], external_model_id=model["value"], car_brand=car_brand)
            session.add(car_model)
            session.commit()
