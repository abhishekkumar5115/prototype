from fastapi import APIRouter, BackgroundTasks
from app.core.event_bus import event_bus
from app.models.event_model import Event

router = APIRouter()

@router.post("/event")
def receive_event(event:Event, background_tasks: BackgroundTasks):
    event_bus.publish(event.eventType, event.dict(),background_tasks)
    return {"message": "Event accepted (processing in background)"}


