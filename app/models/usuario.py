from sqlalchemy import Integer, String, Column, Boolean
from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable= False)
    email = Column(String, unique=True, nullable= False)
    perfil = Column(String, nullable= False)  #Admim, Atendente, Cliente
    senha_hash = Column(String, nullable= False)

    ativo = Column(Boolean, default=True, nullable= False)


