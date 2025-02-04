import config as c

imports = ("tasks",)
broker_url = c.REDIS_URL + "/0"
result_backend = c.REDIS_URL + "/0"
