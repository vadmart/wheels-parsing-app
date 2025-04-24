from backend.src.db.models import WheelRadiusesRange, WheelWidthRange, WheelETRange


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