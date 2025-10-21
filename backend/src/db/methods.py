from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlmodel import select, func, Session

from backend.src.db.new_models import WheelRadiiRange, WheelETsRange, Announcement, Car, AverageViews, ActualCarActivity


def get_actual_car_activities(session: Session):
    statement = select(ActualCarActivity)
    return session.scalars(statement).all()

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
