from datetime import datetime

from backend.app import tasks
from backend.app.config import red
from fastapi import BackgroundTasks
import logging

logger = logging.getLogger(__name__)



class RemainingRequestsCounter:
    REDIS_COUNTER_PATH = "auto_ria:counter"

    def __init__(self):
        logger.info(f"The counter is: {id(self)}")
        self.__remaining_reqs_amount, self.__timestamp = self.get_init_value()
        self.is_queued_to_restore = False

    def update_remaining_reqs_amount(self) -> str:
        return red.json().set(self.REDIS_COUNTER_PATH, "['remaining_reqs_amount']", self.__remaining_reqs_amount)

    def decrease(self):
        if self.__remaining_reqs_amount != 0:
            self.__remaining_reqs_amount -= 1
            self.update_remaining_reqs_amount()
            if not self.is_queued_to_restore:
                # tasks.restore_counter.apply_async(countdown=10)
                bt = BackgroundTasks()
                bt.add_task(self.restore)
                self.is_queued_to_restore = True
            if self.__remaining_reqs_amount == 0:
                self.__timestamp = datetime.now()

    def get_init_value(self):
        value = red.json().get(self.REDIS_COUNTER_PATH)
        if not value:
            red.json().set(self.REDIS_COUNTER_PATH, "$", {"remaining_reqs_amount": 2000,
                                                          "timestamp": None})
            value = red.json().get(self.REDIS_COUNTER_PATH)
        return value["remaining_reqs_amount"], value["timestamp"]

    def restore(self):
        """Sets remaining requests amount to 2000, removes timestamps"""

        self.__remaining_reqs_amount = 2000
        self.__timestamp = None
        self.is_queued_to_restore = False

    def reset(self):
        """Sets remaining requests amount to zero and timestamp to current datetime"""

        self.__remaining_reqs_amount = 0
        self.__timestamp = datetime.now()

    @property
    def remaining_reqs_amount(self):
        return self.__remaining_reqs_amount

    @property
    def timestamp(self):
        return self.__timestamp

    def __repr__(self):
        return f"<Counter: {self.__remaining_reqs_amount}, timestamp: {self.__timestamp}>"

    def to_dict(self):
        return {"remaining_reqs_amount": self.__remaining_reqs_amount,
                "timestamp": self.__timestamp}


class RemainingRequestsCounterSingleton:
    __instance = None

    @classmethod
    def get_instance(cls):
        if not cls.__instance:
            cls.__instance = RemainingRequestsCounter()
        return cls.__instance
