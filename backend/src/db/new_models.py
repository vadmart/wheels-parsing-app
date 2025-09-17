import enum
from datetime import datetime
from decimal import Decimal
from typing import Annotated, Self

from fastapi import Depends

from backend.src import config as c
from sqlmodel import SQLModel, Field, Relationship, create_engine, Session, Enum, Column, UniqueConstraint, select, func
from pydantic import computed_field


class BaseModel(SQLModel):
    id: int | None = Field(default=None, primary_key=True)

    @classmethod
    def get_or_create(cls, session, *args):
        model = args[0]
        statement = select(cls)
        for key, value in model:
            statement = statement.where(getattr(cls, key) == value)
        entity = session.exec(statement).first()
        if not entity:
            entity = cls.model_validate(model)
            session.add(entity)
            session.commit()
            session.refresh(entity)
        return entity


class WheelRadiiRange(BaseModel, table=True):
    __tablename__ = "wheel_radii_range"
    __table_args__ = (UniqueConstraint("wheel_min_radius", "wheel_max_radius"),)

    wheel_min_radius: float
    wheel_max_radius: float
    cars: list["Car"] = Relationship(back_populates="wheel_radii_range")


class WheelETsRange(BaseModel, table=True):
    __tablename__ = "wheel_ets_range"
    __table_args__ = (UniqueConstraint("wheel_min_et", "wheel_max_et"),)

    wheel_min_et: float
    wheel_max_et: float
    cars: list["Car"] = Relationship(back_populates="wheel_ets_range")


class WheelWidthsRange(BaseModel, table=True):
    __tablename__ = "wheel_widths_range"
    __table_args__ = (UniqueConstraint("wheel_min_width", "wheel_max_width"),)

    wheel_min_width: float
    wheel_max_width: float
    cars: list["Car"] = Relationship(back_populates="wheel_widths_range")


class CarBrand(BaseModel, table=True):
    __tablename__ = "car_brand"

    car_brand_name: str = Field(unique=True)
    cars_models: list["CarModel"] = Relationship(back_populates="car_brand")
    external_brand_id: list["ExternalBrandID"] = Relationship(back_populates="car_brand")


class CarModel(BaseModel, table=True):
    __tablename__ = "car_model"
    __table_args__ = (UniqueConstraint("car_brand_id", "car_model_name"),)

    car_brand_id: int | None = Field(default=None, foreign_key="car_brand.id")
    car_brand: CarBrand | None = Relationship(back_populates="cars_models")
    car_model_name: str | None = Field(default=None)
    cars: list["Car"] = Relationship(back_populates="car_model")
    external_model_id: list["ExternalModelID"] = Relationship(back_populates="car_model")


class Car(BaseModel, table=True):
    __tablename__ = "car"
    # __table_args__ = (UniqueConstraint("car_model_id", "year_of_issue"),)

    car_model_id: int | None = Field(default=None, foreign_key="car_model.id")
    car_model: CarModel | None = Relationship(back_populates="cars")
    year_of_issue: int
    wheel_radii_range_id: int | None = Field(default=None, foreign_key="wheel_radii_range.id")
    wheel_radii_range: WheelRadiiRange | None = Relationship(back_populates="cars")
    wheel_ets_range_id: int | None = Field(default=None, foreign_key="wheel_ets_range.id")
    wheel_ets_range: WheelETsRange | None = Relationship(back_populates="cars")
    wheel_widths_range_id: int | None = Field(default=None, foreign_key="wheel_widths_range.id")
    wheel_widths_range: WheelWidthsRange | None = Relationship(back_populates="cars")
    wheel_pcd: str | None = Field(default=None)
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
    external_announcement_id: int = Field(unique=True)
    car_activities: list["ActualCarActivity"] = Relationship(back_populates="announcement")

    @classmethod
    def get_or_create(cls, session, *args):
        model = args[0]
        statement = select(cls).where(cls.external_announcement_id == model.external_announcement_id)
        entity = session.exec(statement).first()
        if entity:
            for key, value in model:
                setattr(entity, key, value)
        else:
            entity = cls.model_validate(model)
            session.add(entity)
        session.commit()
        session.refresh(entity)
        return entity


class ServiceName(str, enum.Enum):
    AUTO_RIA = "auto-ria"
    WHEEL_SIZE = "wheel-size"


class ActualCarActivity(BaseModel, table=True):
    __tablename__ = "actual_car_activity"

    announcement_id: int | None = Field(default=None, foreign_key="announcement.id")
    announcement: Announcement | None = Relationship(back_populates="car_activities")
    fact_created_at: datetime = Field(default_factory=datetime.now)
    favorites_amount: int | None = Field(default=None, nullable=True)
    views_amount: int
    price: int


class ExternalBrandID(BaseModel, table=True):
    __tablename__ = "external_brand_id"
    __table_args__ = (UniqueConstraint("car_brand_id", "service_name"),)

    car_brand_id: int | None = Field(default=None, foreign_key="car_brand.id")
    car_brand: CarBrand | None = Relationship(back_populates="external_brand_id")
    service_name: ServiceName = Field(sa_column=Column(Enum(ServiceName)))
    external_id: str

    @classmethod
    def get_or_create(cls, session, *args):
        model = args[0]
        statement = select(cls).where(cls.car_brand == model.car_brand, cls.service_name == model.service_name)
        entity = session.exec(statement).first()
        if not entity:
            entity = cls.model_validate(model)
            session.add(entity)
            session.commit()
            session.refresh(entity)
        return entity


class ExternalModelID(BaseModel, table=True):
    __tablename__ = "external_model_id"
    __table_args__ = (UniqueConstraint("car_model_id", "service_name"),)

    car_model_id: int | None = Field(default=None, foreign_key="car_model.id")
    car_model: CarModel | None = Relationship(back_populates="external_model_id")
    service_name: ServiceName = Field(sa_column=Column(Enum(ServiceName)))
    external_id: str

    @classmethod
    def get_or_create(cls, session, *args):
        model = args[0]
        statement = select(cls).where(cls.car_model == model.car_model, cls.service_name == model.service_name)
        entity = session.exec(statement).first()
        if not entity:
            entity = cls.model_validate(model)
            session.add(entity)
            session.commit()
            session.refresh(entity)
        return entity


engine = create_engine(
    f"postgresql+psycopg://{c.POSTGRES_USER}:{c.POSTGRES_PASSWORD}@{c.POSTGRES_HOST}:{c.POSTGRES_PORT}/new_wheels")


class WheelWidthsRangePublic(SQLModel):
    wheel_min_width: float
    wheel_max_width: float


class WheelETsRangePublic(SQLModel):
    wheel_min_et: float
    wheel_max_et: float


class WheelRadiiRangePublic(SQLModel):
    wheel_min_radius: float
    wheel_max_radius: float


class CarModelPublic(SQLModel):
    car_model_name: str
    car_brand: "CarBrandPublic" = Field(exclude=True)
    external_model_id: list["ExternalModelIDPublic"] = Field(exclude=True)


class CarModelAUTORIAPublic(CarModelPublic):

    @computed_field
    @property
    def auto_ria_id(self) -> str | None:
        external_model_id_list = list(
            filter(lambda obj: obj.service_name == ServiceName.AUTO_RIA, self.external_model_id))
        if external_model_id_list:
            return external_model_id_list[0].external_id
        return None


class CarBrandPublic(SQLModel):
    car_brand_name: str
    external_brand_id: list["ExternalBrandIDPublic"] = Field(exclude=True)


class CarBrandAUTORIAPublic(CarBrandPublic):
    cars_models: list[CarModelAUTORIAPublic]

    @computed_field
    @property
    def auto_ria_id(self) -> str | None:
        external_brand_id = list(filter(lambda obj: obj.service_name == ServiceName.AUTO_RIA, self.external_brand_id))
        if external_brand_id:
            return external_brand_id[0].external_id
        return None


class ExternalBrandIDPublic(SQLModel):
    service_name: ServiceName = Field(sa_column=Column(Enum(ServiceName)))
    external_id: str


class ExternalModelIDPublic(SQLModel):
    service_name: ServiceName = Field(sa_column=Column(Enum(ServiceName)))
    external_id: str


class CarPublic(SQLModel):
    car_model: CarModelPublic | None = Field(exclude=True)
    year_of_issue: int
    wheel_radii_range: WheelRadiiRangePublic | None
    wheel_ets_range: WheelETsRangePublic | None
    wheel_widths_range: WheelWidthsRangePublic | None
    wheel_pcd: str | None = Field(default=None)

    @computed_field(return_type=str | None)
    @property
    def car_brand_name(self) -> str | None:
        return self.car_model.car_brand.car_brand_name if self.car_model else None

    @computed_field(return_type=str | None)
    @property
    def car_model_name(self) -> str | None:
        return self.car_model.car_model_name if self.car_model else None


class AnnouncementPublic(SQLModel):
    car: CarPublic | None
    is_new: bool
    car_race: int | None
    announcement_created_at: datetime
    announcement_page_url: str
    external_announcement_id: int = Field(unique=True)


class ActualCarActivityPublic(SQLModel):
    announcement: AnnouncementPublic | None
    fact_created_at: datetime
    favorites_amount: int | None
    views_amount: int
    price: int


class AverageViews(SQLModel):
    wheel_min_radius: int
    wheel_max_radius: int
    wheel_min_et: float
    wheel_max_et: float
    average_views: float


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]

if __name__ == "__main__":
    pass
