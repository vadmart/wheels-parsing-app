from datetime import datetime

from starlette.background import BackgroundTask

from backend.app import tasks
from backend.app.config import red
from fastapi import BackgroundTasks
import logging

logger = logging.getLogger(__name__)



class RemainingRequestsCounter:
    REDIS_COUNTER_PATH = "auto_ria:counter"
    REMAINING_REQUESTS_AMOUNT = 2000

    def __init__(self):
        logger.info(f"The counter is: {id(self)}")
        self.set_initial_value()
        self.is_queued_to_restore = False

    def reset(self):
        counter = red.json().get(self.REDIS_COUNTER_PATH)
        counter["remaining_requests_amount"] = 0
        counter["is_queued_to_restore"] = True
        tasks.restore_counter.apply_async(countdown=3600)
        red.json().set("auto_ria:counter", "$", counter)

    def decrease(self):
        counter = red.json().get(self.REDIS_COUNTER_PATH)
        if counter["remaining_requests_amount"] != 0:
            counter["remaining_requests_amount"] -= 1
            if not counter["is_queued_to_restore"]:
                counter["is_queued_to_restore"] = True
                tasks.restore_counter.apply_async(countdown=3600)
            red.json().set("auto_ria:counter", "$", counter)

    def set_initial_value(self):
        if not red.json().get(self.REDIS_COUNTER_PATH):
            red.json().set(self.REDIS_COUNTER_PATH, "$", {"remaining_requests_amount": self.REMAINING_REQUESTS_AMOUNT,
                                                          "is_queued_to_restore": False})

    @property
    def remaining_reqs_amount(self):
        return red.json().get(self.REDIS_COUNTER_PATH, "remaining_requests_amount")

    def __repr__(self):
        return f"<Counter: {self.remaining_reqs_amount}"


class RemainingRequestsCounterSingleton:
    __instance = None

    @classmethod
    def get_instance(cls):
        if not cls.__instance:
            cls.__instance = RemainingRequestsCounter()
        return cls.__instance
