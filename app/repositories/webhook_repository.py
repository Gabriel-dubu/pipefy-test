from sqlalchemy.orm import Session
from app.models.WebhookEvtModel import WebhookEvtModel

class WebhookRepository:
    
    @staticmethod
    def event_exists(
        db: Session,
        event_id: str
    ):
        return db.query(WebhookEvtModel).filter(
            WebhookEvtModel.event_id == event_id
        ).first()
        
    @staticmethod
    def save_event(
        db: Session,
        event_id: str
    ):
        event = WebhookEvtModel(
            event_id=event_id
        )
        db.add(event)
        db.commit()
        
        return event