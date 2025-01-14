import logging
import os

logging.basicConfig(filename="wheels.log", encoding="UTF-8", level=logging.WARNING)
logger = logging.getLogger(__name__)

AUTO_RIA_API_KEY = os.environ["AUTO_RIA_API_KEY"]
AUTO_RIA_USER_ID = os.environ["AUTO_RIA_USER_ID"]
WHEEL_SIZE_USER_KEY = os.environ["WHEEL_SIZE_USER_KEY"]
