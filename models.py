from dataclasses import dataclass
from psycopg import Cursor
from datetime import datetime
from typing import Any


@dataclass
class WheelRadiusesRange:
    wheel_min_radius: float
    wheel_max_radius: float
    id_: int = None

    def save(self, crs: Cursor[Any]):
        with crs.copy(f"""COPY WHEEL_RADIUSES_RANGE (WHEEL_MIN_RADIUS, WHEEL_MAX_RADIUS) FROM STDIN""") as copy:
            copy.write_row((self.wheel_min_radius, self.wheel_max_radius))
        crs.execute("""SELECT WHEEL_RADIUSES_RANGE_ID FROM WHEEL_RADIUSES_RANGE
                            WHERE WHEEL_MIN_RADIUS=%(wheel_min_radius)s AND WHEEL_MAX_RADIUS=%(wheel_max_radius)s""", ({
            "wheel_min_radius": self.wheel_min_radius,
            "wheel_max_radius": self.wheel_max_radius
        }))
        self.id_ = crs.fetchone()[0]


@dataclass
class WheelETRange:
    wheel_min_et: int
    wheel_max_et: int
    id_: int = None

    def save(self, crs: Cursor[Any]):
        with crs.copy(f"""COPY WHEEL_ET_RANGE (WHEEL_MIN_ET, WHEEL_MAX_ET) FROM STDIN""") as copy:
            copy.write_row((self.wheel_min_et, self.wheel_max_et))
        crs.execute("""SELECT WHEEL_ET_RANGE_ID FROM WHEEL_ET_RANGE
                               WHERE WHEEL_MIN_ET=%(wheel_min_et)s AND WHEEL_MAX_ET=%(wheel_max_et)s""", ({
            "wheel_min_et": self.wheel_min_et,
            "wheel_max_et": self.wheel_max_et
        }))
        self.id_ = crs.fetchone()[0]


@dataclass
class WheelWidthRange:
    wheel_min_width: int
    wheel_max_width: int
    id_: int = None

    def save(self, crs: Cursor[Any]):
        # with crs.copy(f"""COPY WHEEL_WIDTH_RANGE (WHEEL_MIN_WIDTH, WHEEL_MAX_WIDTH) FROM STDIN""") as copy:
        #     copy.write_row((self.wheel_min_width, self.wheel_max_width))
        #     pass
        crs.execute("""INSERT INTO WHEEL_WIDTH_RANGE(WHEEL_MIN_WIDTH, WHEEL_MAX_WIDTH) 
                            VALUES (%(wheel_min_width)s, %(wheel_max_width)s)""", ({
                                                        "wheel_min_width": self.wheel_min_width,
                                                        "wheel_max_width": self.wheel_max_width}))
        crs.execute("""SELECT WHEEL_WIDTH_RANGE_ID FROM WHEEL_WIDTH_RANGE
                       WHERE WHEEL_MIN_WIDTH=%(wheel_min_width)s AND WHEEL_MAX_WIDTH=%(wheel_max_width)s""", ({
            "wheel_min_width": self.wheel_min_width,
            "wheel_max_width": self.wheel_max_width
        }))
        self.id_ = crs.fetchone()[0]



@dataclass
class Car:
    id_: int
    make: str
    model: str
    year: int
    is_new: bool
    wheel_radiuses_range_id: int
    wheel_et_range_id: int
    wheel_width_range_id: int
    wheel_pcd: str
    race: int

    def save(self, crs: Cursor[Any]):
        crs.execute("""INSERT INTO CAR VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""", (
            self.id_, self.make, self.model, self.year, self.is_new,
            self.wheel_radiuses_range_id, self.wheel_et_range_id,
            self.wheel_pcd, self.wheel_width_range_id, self.race))


@dataclass
class ActualCarActivity:
    car_id: int
    fact_created_at: datetime
    announcement_created_at: datetime
    favorites_amount: int
    views_amount: int

    def save(self, crs: Cursor):
        crs.execute("""INSERT INTO ACTUAL_CAR_ACTIVITIES(CAR_ID, FACT_CREATED_AT, ANNOUNCEMENT_CREATED_AT, FAVORITES_AMOUNT, VIEWS_AMOUNT)
                        VALUES(%s, %s, %s, %s, %s)""", (
        self.car_id, self.fact_created_at, self.announcement_created_at, self.favorites_amount, self.views_amount))
