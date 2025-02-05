import time

from backend.src.auto_ria.services.remaining_requests_counter import RemainingRequestsCounterSingleton as CounterSingleton
import pytest

def test_counter_is_created_once():
    counter_1 = CounterSingleton.get_instance()
    counter_2 = CounterSingleton.get_instance()
    assert counter_1 is counter_2

def test_counter_restore_after_decreasing():
    counter = CounterSingleton.get_instance()
    for _ in range(2000):
        counter.decrease()
    assert counter.remaining_reqs_amount == 0
    time.sleep(10.6)
    assert counter.remaining_reqs_amount == 2000
