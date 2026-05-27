# Pipefy Backend Integration API

API desenvolvida em Python utilizando FastAPI para gerenciamento de clientes e simulação de integração com o Pipefy via GraphQL.

---

# Tecnologias Utilizadas

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pytest
- Pydantic v2

---

# Estrutura do Projeto

```txt
app/
├── core/
├── models/
├── repositories/
├── routes/
├── schemas/
├── services/
├── main.py
│
tests/
├── test_clients.py
├── test_webhook.py
│
.env
requirements.txt
```

---

# Funcionalidades

## Fluxo 1 - Criação de Cliente

Endpoint responsável por:

- Validar payload
- Persistir cliente no banco local
- Definir status inicial
- Estruturar mutation GraphQL `createCard` do Pipefy

---

## Fluxo 2 - Webhook Pipefy

Endpoint responsável por:

- Processar eventos do Pipefy
- Validar idempotência por `event_id`
- Aplicar regra de prioridade
- Estruturar mutation GraphQL `updateCardField`
- Atualizar status e prioridade localmente

---

# Regras de Negócio

## Prioridade

- Patrimônio >= 200000 → `prioridade_alta`
- Patrimônio < 200000 → `prioridade_normal`

---

# Configuração do Ambiente

## 1. Clonar projeto

```bash
git clone <url-do-repositorio>
```

---

## 2. Criar ambiente virtual

### Windows

```bash
python -m venv venv
```

Ativar:

```bash
venv\Scripts\activate
```

---

## 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

# Variáveis de Ambiente

Criar arquivo `.env` na raiz do projeto:

```env
PIPEFY_PIPE_ID=123456
```

---

# Executando a Aplicação

```bash
uvicorn app.main:app --reload
```

Swagger:

```txt
http://127.0.0.1:8000/docs
```

---

# Executando os Testes

```bash
python -m pytest
```

---

# Exemplos de Requisição

## Criar Cliente

### Endpoint

```txt
POST /clients
```

### Payload

```json
{
  "client_name": "João Silva",
  "client_email": "joao.silva@example.com",
  "type_req": "Atualização cadastral",
  "patrimony_value": 250000
}
```

### Curl

```bash
curl -X POST "http://127.0.0.1:8000/clients" \
-H "Content-Type: application/json" \
-d "{\"client_name\":\"João Silva\",\"client_email\":\"joao.silva@example.com\",\"type_req\":\"Atualização cadastral\",\"patrimony_value\":250000}"
```

---

## Webhook Pipefy

### Endpoint

```txt
POST /webhooks/pipefy/card-updated
```

### Payload

```json
{
  "event_id": "evt_123",
  "card_id": "card_456",
  "client_email": "joao.silva@example.com",
  "timestamp": "2026-05-18T12:00:00Z"
}
```

### Curl

```bash
curl -X POST "http://127.0.0.1:8000/webhooks/pipefy/card-updated" \
-H "Content-Type: application/json" \
-d "{\"event_id\":\"evt_123\",\"card_id\":\"card_456\",\"client_email\":\"joao.silva@example.com\",\"timestamp\":\"2026-05-18T12:00:00Z\"}"
```

---

# Integração GraphQL Pipefy

O projeto possui a estrutura das mutations GraphQL baseada na documentação oficial do Pipefy:

- `createCard`
- `updateCardField`

As mutations estão organizadas na camada de serviço:

```txt
app/services/pipefy_service.py
```

---

# Estratégia de Escalabilidade em Produção (AWS)

Em ambiente produtivo, a arquitetura poderia ser escalada utilizando:

- API Gateway para exposição dos endpoints
- AWS Lambda para processamento serverless
- Amazon RDS PostgreSQL para persistência
- Amazon SQS para fila de webhooks
- DynamoDB para controle de idempotência de eventos
- CloudWatch para monitoramento e logs

Essa abordagem permitiria processar grandes volumes de eventos de webhook com maior resiliência e escalabilidade.

---

# Testes Automatizados

Os testes implementados cobrem:

- Criação de cliente com persistência no banco
- Aplicação da regra de prioridade
- Bloqueio de eventos duplicados

---

# Autor
Gabriel Vieira
