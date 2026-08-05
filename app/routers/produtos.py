from fastapi import APIRouter
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session


from app.database import get_raizes_db
from app.schemas.produto import CriaProduto, AtualizaProduto
from app.models.produto import Produto
from app.models.usuario import Usuario
from app.auth_usuario import administrador, equipe


router = APIRouter()


@router.get("/produtos")
def listar_produtos(db:Session=Depends(get_raizes_db)):
    produtos = db.query(Produto).all()
    return produtos

@router.get("/produtos/{produto_id}")
def listar_produtos_id(produto_id: int, db:Session=Depends(get_raizes_db)):
    produto =  db.query(Produto).filter(Produto.id == produto_id).first()

    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    return produto


@router.put("/produtos/{produto_id}")
def atualiza_produto_id(produto_id: int, dado: AtualizaProduto, db:Session=Depends(get_raizes_db)):
    produto =  db.query(Produto).filter(Produto.id == produto_id).first()

    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    if produto.preco < 0:
        raise HTTPException(status_code=400, detail="preço não pode ser negativo")

    produto.nome = dado.nome
    produto.preco = dado.preco

    db.commit()
    db.refresh(produto)

    return produto


@router.post("/produtos")
def criar_produto(produto: CriaProduto, db: Session=Depends(get_raizes_db)):

    if produto.preco < 0:
        raise HTTPException(status_code=400, detail="preço não pode ser negativo")

    novo_produto = Produto(
        nome = produto.nome,
        preco = produto.preco
    )

    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)

    return novo_produto


@router.delete("/produtos/{produto_id}")
def deletar_produto(produto_id: int, db:Session=Depends(get_raizes_db), usuario_atual: Usuario = Depends(administrador)):
    produto =  db.query(Produto).filter(Produto.id == produto_id).first()

    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    
    dados = {"nome": produto.nome, "preco": produto.preco} 

    db.delete(produto)
    db.commit()

    return {"mensagem": "produto removido",
            "produto": dados}




