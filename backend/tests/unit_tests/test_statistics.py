import pytest

from backend.src.db.methods import get_average_views


class TestStatistics:

    @pytest.fixture(autouse=True)
    def _make_initial_data(self, fake_db):
        from backend.tests import init_test_data
        for data in init_test_data.TEST_DATA:
            fake_db.add(data)
        fake_db.commit()

    def test_get_average_public_views(self, fake_db):
        average_views = get_average_views(fake_db)
        print(average_views)
