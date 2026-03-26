from fastapi import APIRouter
import asyncio
from app.core.event_bus import event_bus
from app.models.event_model import Event

router = APIRouter()

@router.post("/event")
async def receive_event(event:Event):
    await event_bus.publish(event.eventType, event.dict())
    return {"message": "Event accepted (processing in background)"}


