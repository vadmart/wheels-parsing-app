import config as c
from celery import Celery

app = Celery("queued_app", broker=c.REDIS_URL)

@app.task
def hello():
    print("Hello, World")
