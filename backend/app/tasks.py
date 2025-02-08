from celery import shared_task
from backend.app import celery_app
from backend.app import config as c


@celery_app.app.task
def restore_counter():
    """Sets remaining requests amount to 2000, removes timestamps"""

    c.red.json().set("auto_ria:counter", "$", {"remaining_requests_amount": 2000, "is_queued_to_restore": False})
