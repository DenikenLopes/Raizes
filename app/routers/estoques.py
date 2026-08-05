#fastApi
from fastapi import APIRouter, Depends, HTTPException

#modelos e schemas
from app.models.unidade import Unidade
from app.schemas.estoque import CriaEstoque
from app.models.produto import Produto
from app.models.estoque import Estoque

#banco
from app.database import get_raizes_db
from sqlalchemy.orm import Session

router = APIRouter()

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

@router.get("/estoques")
def lista_estoque(db: Session = Depends(get_raizes_db)):
    
    return db.query(Estoque).all()
