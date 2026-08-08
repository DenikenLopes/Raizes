#fastApi
from fastapi import APIRouter, Depends, HTTPException

#modelos e schemas
from app.models.pedido import Pedido
from app.models.item_pedido import ItemPedido
from app.schemas.item_pedido import CriaItemPedido
from app.models.produto import Produto
from app.models.estoque import Estoque

#banco
from app.database import get_raizes_db
from sqlalchemy.orm import Session

router = APIRouter()

"""
schemas
class CriaItemPedido(BaseModel):
    pedido_id: int
    produto_id: int
    quantidade: int

models:
class ItemPedido(Base):
    __tablename__ = "Itens_pedido"
    id = Column(Integer, primary_key=True)
    quantidade = Column(Integer)
    preco_unitario =  Column(Float)

    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
    produto_id = Column(Integer, ForeignKey("produtos.id"))

"""

@router.post("/itens_pedido")
def CriarItem(item: CriaItemPedido, db: Session = Depends(get_raizes_db)):
    
    pedido = db.query(Pedido).filter(Pedido.id == item.pedido_id).first()

    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    if pedido.status in ["Cancelado", "Entregue"]:
        raise HTTPException(status_code=400, detail="Não é possível adicionar itens a este pedido")
    
    produto = db.query(Produto).filter(Produto.id == item.produto_id).first()

    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    if pedido.pago:
        raise HTTPException(status_code=400, detail="Não é possível alterar um pedido já pago")
    
    estoque = db.query(Estoque).filter(Estoque.produto_id == item.produto_id, Estoque.unidade_id == pedido.unidade_id).first()
    
    if not estoque:
        raise HTTPException(status_code=404, detail="Produto não cadastrado nesta unidade")
    if item.quantidade <= 0:
        raise HTTPException(status_code=400, detail="Quantidade deve ser maior que zero")    
    if estoque.quantidade < item.quantidade:
        raise HTTPException(status_code=400, detail={"erro":"estoque insuficiente", "disponivel: ":estoque.quantidade})
    

    #--------------------------------------------------------------------
    novo_item = ItemPedido(

        pedido_id = pedido.id,
        produto_id = produto.id,
        preco_unitario = produto.preco,
        quantidade = item.quantidade

    )

    estoque.quantidade -= item.quantidade

    db.add(novo_item)
    db.commit()
    db.refresh(novo_item)

    return novo_item

@router.delete("/itens_pedido/{item_id}")
def remover_item(item_id: int, db: Session = Depends(get_raizes_db)):

    item = (db.query(ItemPedido).filter(ItemPedido.id == item_id).first())

    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")

    pedido = (db.query(Pedido).filter(Pedido.id == item.pedido_id).first())

    if pedido.pago:
        raise HTTPException(status_code=400, detail="Não é possível remover item de pedido já pago")

    if pedido.status in ["Cancelado", "Entregue"]:
        raise HTTPException(status_code=400, detail="Não é possível alterar este pedido")

    estoque = (db.query(Estoque).filter(Estoque.produto_id == item.produto_id, Estoque.unidade_id == pedido.unidade_id).first())

    if estoque:
        estoque.quantidade += item.quantidade

    dados_item = {
        "id": item.id,
        "produto_id": item.produto_id,
        "quantidade": item.quantidade
    }

    db.delete(item)
    db.commit()

    return {
        "mensagem": "Item removido com sucesso",
        "item": dados_item
    }