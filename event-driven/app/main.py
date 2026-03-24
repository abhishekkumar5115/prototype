from fastapi import FastAPI
from app.api.routes import router
from app.core.event_bus import event_bus

from app.services.log_service import log_storage_service
from app.services.alert_service import alert_service
from app.services.detection_service import detection_service

app = FastAPI()

app.include_router(router)

# Subscribe services
event_bus.subscribe("LOGIN_FAILED", log_storage_service)
event_bus.subscribe("LOGIN_FAILED", alert_service)
event_bus.subscribe("LOGIN_FAILED", detection_service)