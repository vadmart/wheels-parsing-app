from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.src.db.models import WheelRadiusesRange, WheelWidthRange, WheelETRange, Base


def test_manipulating_data_with_multiple_sessions(fake_db):
    params = [WheelRadiusesRange(wheel_min_radius=15, wheel_max_radius=20),
              WheelWidthRange(wheel_min_width=6, wheel_max_width=8),
              WheelETRange(wheel_min_et=20, wheel_max_et=45)]
    tasks = []
    for i, param in enumerate(params):
        with fake_db as session:
            tasks.append(session)
        tasks[i].add(param)
        tasks[i].commit()
        tasks[i].refresh(param)
    assert params[0].wheel_radiuses_range_id
    assert params[1].wheel_width_range_id
    assert params[2].wheel_et_range_id


def test_duplicate_data(fake_db):
    from sqlalchemy import String
    from sqlalchemy.orm import Mapped, mapped_column
    from backend.src.tests.db.database import engine

    class TestEntity(Base):
        __tablename__ = "test_entity"
        id: Mapped[int] = mapped_column(primary_key=True)
        name: Mapped[str] = mapped_column(String(15))

        @classmethod
        def get_or_create(cls, session: Session, **kwargs):
            select_stmt = select(cls).filter_by(id=kwargs["id"])
            selected_obj = session.scalar(select_stmt)
            if selected_obj:
                return selected_obj
            else:
                instance = cls(**kwargs)
                session.add(instance)
                session.commit()
                session.refresh(instance)
                return instance

    TestEntity.metadata.create_all(engine)
    test_entities = (TestEntity(id=1, name="Test1"), TestEntity(id=1, name="Test2"))
    for entity in test_entities:
        entity_from_db = TestEntity.get_or_create(fake_db, id=entity.id)
        assert entity_from_db.id == entity.id
