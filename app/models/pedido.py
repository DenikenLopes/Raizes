from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum

from app.database import Base

class Pedido(Base):
    __tablename__ = "pedidos"
    id = Column(Integer, primary_key=True)
    unidade_id = Column(Integer, ForeignKey("unidades.id"), nullable=False)
    status = Column(String) #Pendente, Em preparo, Pronto, Entregue, Cancelado.
    pago = Column(Boolean, default=False)
    canal_pedido = Column(       
        Enum(        
            "APP",
            "TOTEM",
            "BALCAO",
            "PICKUP",
            "WEB",
            name = "canal_pedido_enum"
        ),
        nullable=False
    )

    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    