from sqlalchemy import Column, Integer, Float, ForeignKey

from app.database import Base

class ItemPedido(Base):
    __tablename__ = "Itens_pedido"
    id = Column(Integer, primary_key=True)
    quantidade = Column(Integer)
    preco_unitario =  Column(Float)

    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
    produto_id = Column(Integer, ForeignKey("produtos.id"))
