from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.core.database import Base

class Client(Base):
    __tablename__ = 'clients'
    
    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String)
    client_email = Column(String, unique=True)
    type_req = Column(String)
    patrimony_value = Column(Float)
    status = Column(String)
    priority = Column(String, nullable=True)