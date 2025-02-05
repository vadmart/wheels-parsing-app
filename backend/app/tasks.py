from celery import shared_task
from backend.app import config as c
from kombu import Connection
import logging

logger = logging.getLogger(__name__)


@shared_task
def restore_counter():
    """Sets remaining requests amount to 2000, removes timestamps"""

    c.red.json().set("auto_ria:counter", "$", {"remaining_reqs_amount": 2000,
                                             "timestamp": None})
    with Connection("redis://redis:6379/0") as conn:
        producer = conn.Producer()
        producer.publish({"event": "counter_restore"}, exchange="counter_exchange", routing_key="counter.restore")
