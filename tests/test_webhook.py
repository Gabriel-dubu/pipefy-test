from urllib import response

from fastapi.testclient import TestClient

from datetime import datetime
from datetime import timezone

from uuid import uuid4

from app.main import app

client = TestClient(app)

def test_webhook_priority():

    unique_email = f'{uuid4()}@teste.com'

    client.post(

        '/clientes',

        json={
            'client_name': 'Teste Webhook',
            'client_email': unique_email,
            'type_req': 'Atualização cadastral',
            'patrimony_value': 250000
        }

    )

    response = client.post(

        '/webhooks/pipefy/card-updated',

        json={
            'event_id': str(uuid4()),
            'card_id': 'card_tst_1',
            'client_email': unique_email,
            'timestamp': datetime.now(timezone.utc).isoformat()
        }

    )

    assert response.status_code == 200

    data = response.json()

    print(data)
    print(response.json())
    assert data['priority'] == 'prioridade_alta'


def test_webhook_duplicate_event():

    unique_email = f'{uuid4()}@teste.com'

    client.post(

        '/clientes',

        json={
            'client_name': 'Teste Duplicado',
            'client_email': unique_email,
            'type_req': 'Atualização cadastral',
            'patrimony_value': 100000
        }

    )

    payload = {
        'event_id': 'evt_duplicate',
        'card_id': 'card_duplicate',
        'client_email': unique_email,
        'timestamp': datetime.now(timezone.utc).isoformat()
    }

    client.post(
        '/webhooks/pipefy/card-updated',
        json=payload
    )

    second_response = client.post(
        '/webhooks/pipefy/card-updated',
        json=payload
    )

    data = second_response.json()

    assert data['message'] == 'Evento já processado'