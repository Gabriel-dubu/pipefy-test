from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session
from app.schemas.webhook_schema import PipefyWebhookEvt
from app.core.database import get_db

from app.services.webhook_service import WebhookService

router = APIRouter()

@router.post('/webhooks/pipefy/card-updated')
def process_pipefy_webhook(
    payload: PipefyWebhookEvt,
    db: Session = Depends(get_db)
):
    return WebhookService.process(
        db,
        payload
    )