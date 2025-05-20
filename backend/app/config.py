import logging
import os

import redis
from redis import asyncio as aioredis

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

def redis_client() -> redis.Redis:
    try:
        return redis.from_url(REDIS_URL, encoding="UTF-8", decode_responses=True)
    except redis.exceptions.ConnectionError as e:
        print("Connection error:", e)
    except Exception as e:
        print("An unexpected error occurred:", e)

def async_redis_client() -> redis.asyncio.Redis:
    try:
        return aioredis.from_url(REDIS_URL, encoding="UTF-8", decode_responses=True)
    except redis.exceptions.ConnectionError as e:
        print("Connection error:", e)
    except Exception as e:
        print("An unexpected error occurred:", e)

red = REDIS_CLIENT

LOGGING_CONFIG = {
    'version': 1,
    'disable_existing_loggers': True,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
        },
    },
    'handlers': {
        'default': {
            'formatter': 'standard',
            'class': 'logging.StreamHandler',
            'stream': 'ext://sys.stdout',  # Default is stderr
        },
        'stream_handler': {
            'formatter': 'standard',
            'class': 'logging.StreamHandler',
            'stream': 'ext://sys.stdout',  # Default is stderr
        },
        'file_handler': {
            'formatter': 'standard',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': 'app.log',
            'maxBytes': 1024 * 1024 * 1,  # = 1MB
            'backupCount': 3,
        },
    },
    'loggers': {
        'uvicorn': {
            'handlers': ['default', 'file_handler'],
            'level': 'TRACE',
            'propagate': False
        },
        'uvicorn.access': {
            'handlers': ['stream_handler', 'file_handler'],
            'level': 'TRACE',
            'propagate': False
        },
        'uvicorn.error': {
            'handlers': ['stream_handler', 'file_handler'],
            'level': 'TRACE',
            'propagate': False
        },
        'uvicorn.asgi': {
            'handlers': ['stream_handler', 'file_handler'],
            'level': 'TRACE',
            'propagate': False
        },

    },
}