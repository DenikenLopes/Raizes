#Modelo de produto para formatação para o Database
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from app.database import Base

class Produto(Base):

    __tablename__ = "produtos"  #(id, nome, preco)
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    preco = Column(Float)

    estoques = relationship("Estoque", back_populates="produto")
