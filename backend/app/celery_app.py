import backend.app.config as c
from celery import Celery

app = Celery("tasks", broker=c.REDIS_URL + "/0", backend=c.REDIS_URL + "/0")
app.config_from_object("backend.app.celeryconfig")
app.autodiscover_tasks()
