from datetime import datetime


class RemainingRequestsCounter:
    def __init__(self):
        self.__remaining_reqs_amount = 2000
        self.__timestamp = None

    def decrease(self):
        if self.__remaining_reqs_amount != 0:
            self.__remaining_reqs_amount -= 1
            if self.__remaining_reqs_amount == 0:
                self.__timestamp = datetime.now()

    def restore(self):
        """Sets remaining requests amount to 30, removes timestamps"""

        self.__remaining_reqs_amount = 30
        self.__timestamp = None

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


class RemainingRequestsCounterSingleton:
    __instance = None

    @classmethod
    def get_instance(cls):
        if not cls.__instance:
            cls.__instance = RemainingRequestsCounter()
        return cls.__instance
