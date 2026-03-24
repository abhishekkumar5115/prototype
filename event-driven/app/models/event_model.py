from pydantic import BaseModel

class Event(BaseModel):
    eventType: str
    userId: str
    ip: str