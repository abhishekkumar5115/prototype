import asyncio
from app.core.event_bus import event_bus
from app.core.event_queue import event_queue


max_retries = 3

async def worker(worker_id):
    print(f"[WORKER {worker_id}] Started...")

    while True:
        event = await event_queue.get()

        event_type = event["eventType"]
        data = event["data"]
        retry = event["retry"]

        try:
            print(f"[WORKER {worker_id}] Processing: {event_type}")

            if event_type in event_bus.subscribers:
                for handler in event_bus.subscribers[event_type]:
                    handler(data)

        except Exception as e:
            print(f"[ERROR] Worker {worker_id} failed: {e}")

            if retry < max_retries:
                print(f"[RETRY] Re-queuing event (attempt {retry+1})")

                event["retry"] += 1
                await event_queue.put(event)
            else:
                print(f"[FAILED] Event moved to dead queue: {data}")

        finally:
            event_queue.task_done()