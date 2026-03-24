from fastapi import APIRouter
from app.core.event_bus import event_bus
from app.models.event_model import Event

router = APIRouter()

@router.post("/event")
def receive_event(event:Event):
    event_bus.publish(event.eventType, event.dict())
    return {"message": "Event processed"}


