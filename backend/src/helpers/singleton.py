# USELESS FOR NOW

from typing import Type, TypeVar, Any


class SingletonMeta(type):
    _instances: dict[type, Any] = {}

    def __call__[T](cls: Type[T], *args, **kwargs) -> T:
        if cls not in cls.__instances:
            instance = super().__call__(*args, **kwargs)
            cls.__instances[cls] = instance
        # cleanup instances with parameters that differ from current instance's parameters
        cls.__cleanup_instances()
        return cls.__instances[cls]

    def __cleanup_instances(cls):
        """
        Cleaning instances so if we instantiate subclass with a new values, the instances with others will be cleaned up
        """
        to_delete = [k for k in cls._instances if key]
        for key in cls._instances:
            if key is not cls:
                del cls._instances[key]
