from fastapi import FastAPI

from app.routes.client_routes import router as client_router
from app.routes.webhook_routes import router as webhook_router

from app.core.database import engine
from app.core.database import Base
from app.models.ClientModel import Client
from app.models.WebhookEvtModel import WebhookEvtModel

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(client_router)
app.include_router(webhook_router)

@app.get('/')
def home():
    return {
        'message': 'API Funcionou!'
    }
    