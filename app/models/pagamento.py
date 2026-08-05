from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Pagamento(Base):
    __tablename__= "pagamentos"
    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
    valor = Column(Float)

    forma_pagamento = Column(String)
    status = Column(String)

    transacao_id = Column(String)
    mensagem = Column(String)

    pedido = relationship("Pedido")

