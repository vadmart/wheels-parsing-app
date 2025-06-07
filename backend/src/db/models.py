from datetime import date, datetime
from email.policy import default
from typing import List
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy import String, ForeignKey, func, create_engine, select
from sqlalchemy.orm import Mapped, DeclarativeBase, mapped_column, Session, relationship
from sqlmodel import Field, SQLModel


class Base(DeclarativeBase):

    @classmethod
    def create(cls, session: Session, **kwargs):
        instance = ActualCarActivity(**kwargs)
        session.add(instance)
        session.commit()
        session.refresh(instance)
        return instance

    @classmethod
    def get_or_create(cls, session: Session, **kwargs):
        select_stmt = select(cls).filter_by(**kwargs)
        print("Select statement:", select_stmt)
        selected_obj = session.scalar(select_stmt)
        if selected_obj:
            return selected_obj
        else:
            instance = cls(**kwargs)
            session.add(instance)
            session.commit()
            session.refresh(instance)
            return instance


class WheelRadiusesRange(Base):
    __tablename__ = "wheel_radiuses_range"

    wheel_radiuses_range_id: Mapped[int] = mapped_column(primary_key=True)
    wheel_min_radius: Mapped[float]
    wheel_max_radius: Mapped[float]
    cars: Mapped[List["Car"]] = relationship(back_populates="wheel_radiuses_range")


class WheelRadiusesRangePublic(WheelRadiusesRange):
    wheel_radiuses_range_id = None


class WheelETRange(Base):
    __tablename__ = "wheel_et_range"

    wheel_et_range_id: Mapped[int] = mapped_column(primary_key=True)
    wheel_min_et: Mapped[float]
    wheel_max_et: Mapped[float]
    cars: Mapped[List["Car"]] = relationship(back_populates="wheel_et_range")


class WheelETRangePublic(WheelETRange):
    wheel_et_range_id = None


class WheelWidthRange(Base):
    __tablename__ = "wheel_width_range"

    wheel_width_range_id: Mapped[int] = mapped_column(primary_key=True)
    wheel_min_width: Mapped[float]
    wheel_max_width: Mapped[float]
    cars: Mapped[List["Car"]] = relationship(back_populates="wheel_width_range")


class WheelWidthRangePublic(WheelWidthRange):
    wheel_width_range_id = None


class Car(Base):
    __tablename__ = "car"

    car_id: Mapped[int] = mapped_column(primary_key=True)
    car_brand: Mapped[str] = mapped_column(String(25))
    car_model: Mapped[str] = mapped_column(String(60))
    year_of_issue: Mapped[int]
    is_new: Mapped[bool]
    wheel_radiuses_range_id: Mapped[int] = mapped_column(ForeignKey("wheel_radiuses_range.wheel_radiuses_range_id"))
    wheel_radiuses_range: Mapped["WheelRadiusesRange"] = relationship(back_populates="cars")
    wheel_et_range_id: Mapped[int] = mapped_column(ForeignKey("wheel_et_range.wheel_et_range_id"))
    wheel_et_range: Mapped["WheelETRange"] = relationship(back_populates="cars")
    wheel_width_range_id: Mapped[int] = mapped_column(ForeignKey("wheel_width_range.wheel_width_range_id"))
    wheel_width_range: Mapped["WheelWidthRange"] = relationship(back_populates="cars")
    wheel_pcd: Mapped[str]
    race: Mapped[int]
    announcement_created_at: Mapped[datetime]
    car_page_url: Mapped[str] = mapped_column(String(100))
    actual_car_activities: Mapped[List["ActualCarActivity"]] = relationship(back_populates="car")

    @classmethod
    def get_or_create(cls, session: Session, **kwargs):
        select_stmt = select(cls).filter_by(car_id=kwargs["car_id"])
        selected_obj = session.scalar(select_stmt)
        if selected_obj:
            return selected_obj
        else:
            instance = cls(**kwargs)
            session.add(instance)
            session.commit()
            session.refresh(instance)
            return instance


class CarPublic(Car):
    car_id = None


class ActualCarActivity(Base):
    __tablename__ = "actual_car_activity"

    activity_id: Mapped[int] = mapped_column(primary_key=True)
    car_id: Mapped[int] = mapped_column(ForeignKey("car.car_id"))
    car: Mapped["Car"] = relationship(back_populates="actual_car_activities")
    fact_created_at: Mapped[datetime] = mapped_column(insert_default=func.now())
    favorites_amount: Mapped[int]
    views_amount: Mapped[int]
    price: Mapped[int]


class ActualCarActivityPublic(ActualCarActivity):
    activity_id = None


class CarsModels(Base):
    __tablename__ = "cars_models"
    id: Mapped[int] = mapped_column(primary_key=True)
    data: Mapped[list] = mapped_column(JSONB())
