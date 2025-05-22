import json

from celery.result import AsyncResult
from celery.signals import task_revoked, task_success

from backend.src.config import redis_client


@task_revoked.connect
@task_success.connect
def task_sent_handler(sender=None, result=None, **kwargs):
    # information about task are located in headers for task messages
    # using the task protocol version 2.
    if sender:  # Check that sender exists
        task_id = sender.request.id
        task = AsyncResult(task_id)
        redis = redis_client()
        with redis.pubsub() as listener:
            listener.subscribe("sse:general")
            message = {"task_id": task_id, "task_status": task.status}
            redis.publish("sse:general", json.dumps(message))