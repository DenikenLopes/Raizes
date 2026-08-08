#fastApi
from fastapi import APIRouter, Depends, HTTPException
from app.auth_usuario import equipe
from app.models.usuario import Usuario
from app.models.pedido import Pedido
from app.models.item_pedido import ItemPedido

#modelos e schemas
from app.models.unidade import Unidade
from app.schemas.estoque import CriaEstoque
from app.models.produto import Produto
from app.models.estoque import Estoque

#banco
from app.database import get_raizes_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.get("/estoques")
def lista_estoque(db: Session = Depends(get_raizes_db)):

    pedido = (db.query(Pedido).all())

    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    itens = (db.query(ItemPedido).all())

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







    
    return db.query(Estoque).all()

@router.post("/estoques")
def criar_estoque(dado: CriaEstoque,db: Session = Depends(get_raizes_db)):
    
    produto = (db.query(Produto).filter(Produto.id == dado.produto_id).first())

    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    unidade = (db.query(Unidade).filter(Unidade.id == dado.unidade_id).first())

    if not unidade:
        raise HTTPException(status_code=404, detail="Unidade não encontrada")

    estoque_existente = (db.query(Estoque).filter(
            Estoque.produto_id == dado.produto_id,
            Estoque.unidade_id == dado.unidade_id
        ).first()
    )

    if dado.quantidade < 0:
        raise HTTPException(status_code=400, detail="Quantidade não pode ser negativa")

    if estoque_existente:
        raise HTTPException(status_code=400, detail="Esse produto já possui estoque nesta unidade")

    novo_estoque = Estoque(

        produto_id=dado.produto_id,
        unidade_id=dado.unidade_id,
        quantidade=dado.quantidade
    
    )

    db.add(novo_estoque)
    db.commit()
    db.refresh(novo_estoque)

    return novo_estoque


@router.put("/estoques/{estoque_id}")
def atualizar_estoque(estoque_id: int, quantidade: int, db: Session = Depends(get_raizes_db)):

    estoque = (db.query(Estoque).filter(Estoque.id == estoque_id).first())

    if not estoque:
        raise HTTPException(status_code=404, detail="Estoque não encontrado")

    if quantidade <= 0:
        raise HTTPException(status_code=400, detail="Quantidade inválida")

    estoque.quantidade += quantidade

    db.commit()
    db.refresh(estoque)

    return estoque
