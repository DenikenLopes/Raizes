from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base

class Unidade(Base):

    __tablename__ = "unidades"  
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    cidade = Column(String)
    estado = Column(String)

    estoques = relationship("Estoque", back_populates="unidade")