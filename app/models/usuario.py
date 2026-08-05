from sqlalchemy import Integer, String, Column
from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    email = Column(String, unique=True)
    perfil = Column(String)  #Admim, Atendente, Cliente
    senha_hash = Column(String)


