import backend.app.config as c

imports = ("backend.app.tasks", "backend.app.parser", "backend.src.tests.test_api")
broker_url = c.REDIS_URL + "/0"
result_backend = c.REDIS_URL + "/0"
