class SingletonMeta(type):
    __instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls.__instances:
            instance = super().__call__(*args, **kwargs)
            cls.__instances[cls] = instance
        cls.__cleanup_instances()
        return cls.__instances[cls]

    def __cleanup_instances(cls):
        """
        Cleaning instances so if we instantiate subclass with a new values, the instances with others will be cleaned up
        """
        for key in cls.__instances:
            if key is not cls:
                del cls.__instances[key]
