import json

from celery.result import AsyncResult
from celery.signals import task_success, task_revoked

from backend.src import config as c, celery_app
from backend.src.config import redis_client


@celery_app.app.task
def restore_counter():
    # TODO: change restore counter logic
    """Sets remaining requests amount to 2000, removes timestamps"""

    c.red.json().set("auto_ria:counter", "$", {"remaining_requests_amount": 2000, "is_queued_to_restore": False})


