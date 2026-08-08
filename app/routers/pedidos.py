from fastapi import APIRouter
from fastapi import Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_raizes_db

from app.models.usuario import Usuario
from app.auth_usuario import obter_usuario_atual, equipe
from app.schemas.pedido import CriarPedido, AtualizarStatus
from app.schemas.pedido import CanalPedido
from app.models.pedido import Pedido
from app.models.cliente import Cliente
from app.models.item_pedido import ItemPedido
from app.models.unidade import Unidade
from app.models.produto import Produto

router = APIRouter()

#---------------------------------------------------
#LISTAR:

@router.get("/pedidos")
def listar_pedido(canal_pedido: CanalPedido | None = Query(default=None, alias="CanalPedido"), db: Session = Depends(get_raizes_db), 
                  usuario_atual: Usuario = Depends(equipe)):
    
    consulta = db.query(Pedido)

    if canal_pedido is not None:
        consulta = consulta.filter(Pedido.canal_pedido == canal_pedido.value)

    return consulta.all()


#---------------------------------------------
#NOVO PEDIDO:

@router.post("/pedidos")
def cria_pedidos(pedido: CriarPedido, db: Session = Depends(get_raizes_db)):
    
    cliente = db.query(Cliente).filter(Cliente.id == pedido.cliente_id, Cliente.ativo == True).first()

    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    unidade = db.query(Unidade).filter(Unidade.id == pedido.unidade_id).first()

    if not unidade:
        raise HTTPException(status_code=404, detail="Unidade não existe")

    novo_pedido = Pedido(

        cliente_id = pedido.cliente_id,
        unidade_id = pedido.unidade_id,
        canal_pedido = pedido.canal_pedido.value,
        status = "Pendente",
        pago = False
        
        )

    db.add(novo_pedido)
    db.commit()
    db.refresh(novo_pedido)

    return novo_pedido


@router.get("/pedidos/{pedido_id}/itens")
def listar_itens(pedido_id: int, db: Session = Depends(get_raizes_db)):
    pedido = (db.query(Pedido).filter(Pedido.id == pedido_id).first())

    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    itens = (db.query(ItemPedido).filter(ItemPedido.pedido_id == pedido_id).all())

    resposta = []

    for item in itens:
        produto = (db.query(Produto).filter(Produto.id == item.produto_id).first())

        resposta.append(
            {
                "item_id": item.id,
                "produto_id": item.produto_id,
                "nome": produto.nome,
                "quantidade": item.quantidade,
                "preco_unitario": item.preco_unitario,
                "subtotal": item.quantidade * item.preco_unitario
            }
        )

    return resposta



@router.get("/pedidos/{pedido_id}")
def buscar_pedido(pedido_id: int, db: Session = Depends(get_raizes_db)):

    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()

    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    return pedido

#------------------------------------------------
#ATUALIZAR STATUS

@router.put("/pedidos/{pedido_id}/status")
def Atualizar_Status(pedido_id: int, estado: AtualizarStatus, db: Session = Depends(get_raizes_db), 
                     usuario_atual: Usuario = Depends(equipe)):
    
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()

    if not pedido:
        raise HTTPException(status_code=404, detail="pedido não encontrado")

    pedido.status = estado.status.value

    db.commit()
    db.refresh(pedido)

    return pedido


#----------------------------------------------------
#TOTAL DA QUANTIDADE X PREÇO UNITÁRIO:

@router.get("/pedidos/{pedido_id}/total")
def calcular_total(pedido_id: int, db: Session = Depends(get_raizes_db)):
    
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()
    if not pedido:
        raise HTTPException(status_code= 404, detail="Pedido não encontrado")
    
    itens = db.query(ItemPedido).filter(ItemPedido.pedido_id == pedido_id).all()

    total = 0
    for i in itens:
        total += i.quantidade * i.preco_unitario

    return {
        "pedido_id": pedido_id,
        "valor total": total
    }

