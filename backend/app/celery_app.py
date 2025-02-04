import config as c
from celery import Celery

app = Celery("queued_app", broker=c.REDIS_URL + "/0", backend=c.REDIS_URL + "/0")
app.config_from_object("celeryconfig")
app.autodiscover_tasks()
