import backend.src.config as c

imports = ("backend.src.tasks.handlers", "backend.src.tasks.parser", "backend.src.tests.test_api")
broker_url = c.REDIS_URL + "/0"
result_backend = c.REDIS_URL + "/0"
