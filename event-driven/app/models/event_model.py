from pydantic import BaseModel

class Event(BaseModel):
    eventId: str
    eventType: str
    userId: str
    ip: str