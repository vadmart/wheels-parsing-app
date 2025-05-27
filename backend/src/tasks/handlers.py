import json

from celery.app.task import Context
from celery.result import AsyncResult
from celery.signals import task_revoked, task_success

from backend.src.config import redis_client


@task_revoked.connect
def task_revoked_handler(sender=None, request: Context = None, **kwargs):
    if sender and request:
        redis = redis_client()
        with redis.pubsub() as listener:
            listener.subscribe("sse:general")
            message = {"task_id": request.id, "task_status": sender.state}
            redis.publish("sse:general", json.dumps(message))


@task_success.connect
def task_success_handler(sender=None, result=None, **kwargs):
    # information about task are located in headers for task messages
    # using the task protocol version 2.
    if sender:  # Check that sender exists
        task_id = sender.request.id
        task = AsyncResult(task_id)
        redis = redis_client()
        with redis.pubsub() as listener:
            listener.subscribe("sse:general")
            message = {"task_id": task_id, "task_status": task.state}
            redis.publish("sse:general", json.dumps(message))