#Modelo de cliente para formatação para o Database
from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    email = Column(String, unique=True, nullable= False)
    tel = Column(String)

    lgpd = Column(Boolean, default=False)
    ativo = Column(Boolean, default= True)
    