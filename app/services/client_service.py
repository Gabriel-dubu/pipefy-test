from sqlalchemy.orm import Session

from app.repositories.client_repository import ClientRepository
from app.services.pipefy_service import build_create_card_payload

class ClientService:

    @staticmethod
    def create(
        db: Session,
        payload
    ):

        client = ClientRepository.create(
            db,
            payload
        )

        if not client:
            return {
                'message': 'Cliente já cadastrado'
            }

        pipefy_payload = build_create_card_payload(client)

        print(pipefy_payload)

        return {
            'message': 'Cliente criado',
            'client': {
                'id': client.id,
                'client_name': client.client_name,
                'client_email': client.client_email,
                'status': client.status
            }
        }