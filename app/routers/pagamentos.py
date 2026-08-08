from app.schemas.pagamento import CriaPagamento, RespostaPagamento
from app.auth_usuario import obter_usuario_atual
from app.models.usuario import Usuario
from app.models.pagamento import Pagamento
from app.services.pagamento_mock import pagamento_mock

from app.models.pedido import Pedido
from app.models.item_pedido import ItemPedido

from fastapi import APIRouter
from fastapi import Depends, HTTPException

from sqlalchemy.orm import Session
from app.database import get_raizes_db

router = APIRouter()

"""
class CriaPagamento(BaseModel):
    pedido_id: int
    Forma_Pagamento: str

"""
@router.post("/pagamentos", response_model=RespostaPagamento, status_code=201)
def pagamento(dado: CriaPagamento, db: Session = Depends(get_raizes_db),
              usuario_atual: Usuario = Depends(obter_usuario_atual)):

    # CONSULTAR TABELAS:

        # TABELA Pedido
    pedido = db.query(Pedido).filter(Pedido.id == dado.pedido_id).first()
        #pedido existe? :
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")
    
    if pedido.status in ["Cancelado", "Entregue"]:
        raise HTTPException(status_code=400, detail="Este pedido não pode ser pago")

    if pedido.pago:
        raise HTTPException(status_code=400, detail="Pedido já está pago")

    
        # TABELA item_pedido
    itens = db.query(ItemPedido).filter(ItemPedido.pedido_id == dado.pedido_id).all() 
        #itens existe?
    if not itens:
        raise HTTPException(status_code=404, detail="Pedido não tem itens")


    # SOMA VALORES 

    total = 0
    for i in itens:
        total += i.quantidade * i.preco_unitario

    resposta_mock = pagamento_mock(

        pedido_id=pedido.id,
        valor= total,
        forma_pagamento=dado.forma_pagamento

    )

    novo_pagamento = Pagamento(

        pedido_id = dado.pedido_id,
        valor = total,
        forma_pagamento = resposta_mock["forma_pagamento"],
        status = resposta_mock["status"],
        transacao_id = resposta_mock["transacao_id"],
        mensagem = resposta_mock["mensagem"]
         
    )

    if resposta_mock["status"] == "APROVADO":
        pedido.pago = True

    db.add(novo_pagamento)
    db.commit()
    db.refresh(novo_pagamento)

    return novo_pagamento

    """
class Pagamento(Base):
    __tablename__= "pagamentos"
    id = Column(Integer, primary_key=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
    valor = Column(Float)

    forma_pagamento = Column(String)
    status = Column(String)
    
    transacao_id = Column(String)
    mensagem = Column(String)

    pedido = relationship("pedido")

   
    --------------------------------------------------------

  class Pedido(Base):
    __tablename__ = "pedidos"
    id = Column(Integer, primary_key=True)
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
    

    """

    #cria um novo registro:


    #Commit()