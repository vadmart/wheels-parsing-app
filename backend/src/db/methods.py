from typing import Sequence

from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlmodel import select, func, Session, and_

from backend.src.db.new_models import WheelRadiiRange, WheelETsRange, Announcement, Car, AverageViews, ActualCarActivity
from backend.src.type.models import CarActivityFilters


def get_actual_car_activities(session: Session, filters: CarActivityFilters | None = None) -> Sequence[ActualCarActivity]:
    stmt = select(ActualCarActivity)
    sqla_clauses = []

    # if filters.car_brand_name is not None:
    #     sqla_clauses.append(ActualCarActivity.brand == filters.brand)
    if filters:
        if filters.min_price is not None:
            sqla_clauses.append(ActualCarActivity.price >= filters.min_price)

        if filters.max_price is not None:
            sqla_clauses.append(ActualCarActivity.price <= filters.max_price)

        # if filters.model_year is not None:
        #     sqla_clauses.append(Car.year_of_issue == filters.model_year)

            # Применение всех условий, если они есть
        if sqla_clauses:
            stmt = stmt.where(and_(*sqla_clauses)).limit(10) # TODO: make limit applicable by agent

        # Выполнение запроса
    return session.exec(stmt).all()

async def aget_actual_car_activities(session: AsyncSession):
    statement = select(ActualCarActivity)
    return (await session.scalars(statement)).all()


def get_average_views(session: Session) -> list[AverageViews]:
    statement = (select(WheelRadiiRange.wheel_min_radius, WheelRadiiRange.wheel_max_radius,
                        WheelETsRange.wheel_min_et, WheelETsRange.wheel_max_et,
                        func.round(func.avg(ActualCarActivity.views_amount), 2))
    .join(Announcement, ActualCarActivity.announcement_id == Announcement.id)
    .join(Car, Car.id == Announcement.car_id)
    .join(WheelRadiiRange, WheelRadiiRange.id == Car.wheel_radii_range_id)
    .join(WheelETsRange, WheelETsRange.id == Car.wheel_ets_range_id)
    .group_by(
        WheelRadiiRange.wheel_min_radius, WheelRadiiRange.wheel_max_radius,
        WheelETsRange.wheel_min_et, WheelETsRange.wheel_max_et))
    rows = session.exec(statement).all()
    return [AverageViews(wheel_min_radius=row[0],
                         wheel_max_radius=row[1],
                         wheel_min_et=row[2],
                         wheel_max_et=row[3],
                         average_views=row[4]) for row in rows]
