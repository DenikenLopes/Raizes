from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_raizes_db
from app.models.unidade import Unidade
from app.models.produto import Produto
from app.models.estoque import Estoque


router = APIRouter()


@router.get("/cardapio/{unidade_id}")
def listar_cardapio(unidade_id: int, db: Session = Depends(get_raizes_db)):

    unidade = (db.query(Unidade).filter(Unidade.id == unidade_id).first())

    if not unidade:
        raise HTTPException(status_code=404, detail="Unidade não encontrada")

    estoques = (db.query(Estoque).filter(Estoque.unidade_id == unidade_id, Estoque.quantidade > 0).all()
    )

    produtos = []

    for estoque in estoques:

        produto = (db.query(Produto).filter(Produto.id == estoque.produto_id).first())

        if produto:
            produtos.append(
                {
                    "produto_id": produto.id,
                    "nome": produto.nome,
                    "preco": produto.preco,
                    "quantidade_disponivel": estoque.quantidade
                }
            )

    return {
        "unidade_id": unidade.id,
        "unidade": unidade.nome,
        "cardapio": produtos
    }