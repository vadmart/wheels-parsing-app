import logging
import os

import redis

logging.basicConfig(filename="wheels.log",
                    encoding="UTF-8",
                    level=logging.WARNING,
                    format="%(asctime)s %(levelname)s %(message)s")# logger = logging.getLogger(__name__)

AUTO_RIA_API_KEY = os.environ["AUTO_RIA_API_KEY"]
AUTO_RIA_USER_ID = os.environ["AUTO_RIA_USER_ID"]
AUTO_RIA_BASE_URL = os.environ["AUTO_RIA_BASE_URL"]
AUTO_RIA_BASE_API_URL = os.environ["AUTO_RIA_BASE_API_URL"]
WHEEL_SIZE_USER_KEY = os.environ["WHEEL_SIZE_USER_KEY"]
WHEEL_SIZE_BASE_API_URL = os.environ["WHEEL_SIZE_BASE_API_URL"]
ORIGIN = os.environ["ORIGIN"]
REDIS_URL = os.environ["REDIS_URL"]
POSTGRES_USER = os.environ["POSTGRES_USER"]
POSTGRES_DB = os.environ["POSTGRES_DB"]
POSTGRES_HOST = os.environ["POSTGRES_HOST"]
POSTGRES_PORT = os.environ["POSTGRES_PORT"]
POSTGRES_PASSWORD_FILE = os.environ["POSTGRES_PASSWORD_FILE"]

with open(POSTGRES_PASSWORD_FILE, "r") as file:
    POSTGRES_PASSWORD = file.read()

print("POSTGRES_PASSWORD:", POSTGRES_PASSWORD)

REDIS_CLIENT = redis.from_url(REDIS_URL)

red = REDIS_CLIENT
