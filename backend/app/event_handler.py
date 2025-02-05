from kombu import Queue, Consumer, Connection, Exchange, Queue
from backend.app import config as c

def handle_counter_restore(body, message):
    if body.get("event") == "counter_restore":
        from backend.src.auto_ria.services.remaining_requests_counter import RemainingRequestsCounterSingleton as CounterSingleton
        counter = CounterSingleton.get_instance()
        counter.restore()
    message.ack()

ex = Exchange(name="counter_exchange")
q = Queue(name="counter_queue", exchange=ex, routing_key="counter.restore")

with Connection("redis://redis:6379/0") as conn:
    with Consumer(conn, queues=[q], callbacks=[handle_counter_restore], accept=["json"]) as consumer:
        while True:
            conn.drain_events()
