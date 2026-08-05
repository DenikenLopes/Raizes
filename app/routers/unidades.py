from fastapi import APIRouter
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

#importa database, schemas e models
from app.database import get_raizes_db
from app.schemas.unidade import CriaUnidade, AtualizaUnidade
from app.models.unidade import Unidade

router = APIRouter()

from fastapi import APIRouter
router = APIRouter()

@router.get("/unidades")
def listar_unidades(db: Session=Depends(get_raizes_db)):
    return db.query(Unidade).all()

@router.post("/unidade")
def Cria_Unidade(unidade: CriaUnidade, db: Session=Depends(get_raizes_db)):

    nova_unidade = Unidade(
        nome = unidade.nome,
        cidade = unidade.cidade,
        estado = unidade.estado
    )

    db.add(nova_unidade)
    db.commit()
    db.refresh(nova_unidade)

    return nova_unidade
