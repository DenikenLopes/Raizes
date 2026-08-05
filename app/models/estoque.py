from sqlalchemy import Integer, Column, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Estoque(Base):
    __tablename__ = "estoques"
    id = Column(Integer, primary_key=True)
    quantidade = Column(Integer)

    unidade_id = Column(Integer, ForeignKey("unidades.id"))
    produto_id = Column(Integer, ForeignKey("produtos.id"))

    produto = relationship("Produto", back_populates=("estoques"))
    unidade = relationship("Unidade", back_populates=("estoques"))


    """
ForeignKey

    Cria a ligação no banco.

relationship()

    Cria a ligação nos objetos Python.

back_populates

    Faz a ligação funcionar nos dois sentidos.


    """
