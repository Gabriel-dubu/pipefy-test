from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.ClientModel import Client

class ClientRepository:
    
    @staticmethod
    def create(db: Session, data: dict):
        try:
            client = Client(
                client_name=data.client_name,
                client_email=data.client_email,
                type_req=data.type_req,
                patrimony_value=data.patrimony_value,
                status="Aguardando Análise"
            )
            
            db.add(client)
            db.commit()
            db.refresh(client)
            
            return client
        except IntegrityError:
            db.rollback()
            return None
    
    @staticmethod
    def getUserByEmail(
        db: Session,
        email: str
    ):
        return db.query(Client).filter(
            Client.client_email == email
        ).first()
        
    @staticmethod
    def updateStatusAndPriority(
        db: Session,
        client: Client,
        priority: str
    ):
        client.status = 'Processado'
        client.priority = priority
        
        db.commit()
        db.refresh(client)
        return client
        
        