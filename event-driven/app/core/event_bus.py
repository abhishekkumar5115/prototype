from app.core.event_queue import event_queue


class EventBus:
    def __init__(self):
        self.subscribers = {}

    def subscribe(self,event_type, handler):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(handler)
    

    async def publish(self, event_type, data):
        print(f"[EVENT BUS] Queuing: {event_type}")

        await event_queue.put({
            "eventType": event_type,
            "data": data,
            "retry":0
        })
    
        


event_bus = EventBus()