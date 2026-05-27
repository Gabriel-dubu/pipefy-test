from pydantic import BaseModel
from datetime import datetime

class PipefyWebhookEvt(BaseModel):
    event_id: str
    card_id: str
    client_email: str
    timestamp: datetime