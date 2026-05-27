from sqlalchemy.orm import Session

from app.repositories.webhook_repository import WebhookRepository
from app.repositories.client_repository import ClientRepository

from app.services.pipefy_service import build_update_card_payload

class WebhookService:
    
    @staticmethod
    def process(
        db: Session,
        payload
    ):
        event_exists = WebhookRepository.event_exists(
            db,
            payload.event_id
        )
        
        if event_exists:
            return {
                'message': 'Evento já processado'
            }
        
        client = ClientRepository.getUserByEmail(
            db,
            payload.client_email
        )
        
        if not client:
            return {
                'message': 'Cliente não encontrado'
            }
        
        if client.patrimony_value >= 200000:
            priority = 'prioridade_alta'
        else:
            priority = 'prioridade_normal'
            
        status_payload = build_update_card_payload(
            payload.card_id,
            'status',
            'Processado'
        )
        
        priority_payload = build_update_card_payload(
            payload.card_id,
            'priority',
            priority
        )
        
        print(status_payload)
        print(priority_payload)
        
        ClientRepository.updateStatusAndPriority(
            db,
            client,
            priority
        )
        
        WebhookRepository.save_event(
            db,
            payload.event_id
        )
        
        return {
            'message': 'Webhook processado',
            'priority': priority
        }