from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.schemas.client_schema import CreateClientSchema
from app.services.client_service import ClientService
from app.core.database import get_db

router = APIRouter()

@router.get('/clientes')
def list_clients():
    return {
        'message': 'Lista de clientes'
    }
    
@router.post('/clientes')
def create_client(
    payload: CreateClientSchema,
    db: Session = Depends(get_db)
):
    return ClientService.create(
        db,
        payload
    )