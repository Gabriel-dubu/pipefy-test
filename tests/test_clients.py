from fastapi.testclient import TestClient
from uuid import uuid4

from app.main import app

client = TestClient(app)

def test_create_client():
    unique_email = f'{uuid4()}@teste.com'
    
    response = client.post(
        '/clientes',
        json={
            'client_name': 'Teste',
            'client_email': unique_email,
            'type_req': 'Atualização cadastral',
            'patrimony_value': 100000
        }
    )
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert data['client']['client_name'] == 'Teste'
    assert data['client']['status'] == 'Aguardando Análise'