from backend.app.celery_app import app
from celery import shared_task
from backend.app.config import red


@shared_task
def restore_counter():
    """Sets remaining requests amount to 2000, removes timestamps"""
    red.json().set("auto_ria:counter", "$", {"remaining_reqs_amount": 2000,
                                                          "timestamp": None})
