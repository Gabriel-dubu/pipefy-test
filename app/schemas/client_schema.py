from pydantic import BaseModel, EmailStr

class CreateClientSchema(BaseModel):
    client_name: str
    client_email: EmailStr
    type_req: str
    patrimony_value: float