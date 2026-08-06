from fastapi import APIRouter
from fastapi import Depends, HTTPException
from app.lgpd import email_anonimo, tel_anonimo
from app.auth_usuario import administrador, equipe

from app.schemas.cliente import Cria_Cliente
from app.models.cliente import Cliente
from app.models.usuario import Usuario

#banco
from app.database import get_raizes_db
from sqlalchemy.orm import Session


router = APIRouter()

@router.get("/clientes")
def listar_clientes(db: Session = Depends(get_raizes_db)):

    clientes = db.query(Cliente).filter(Cliente.ativo == True).all()

    if not clientes:
        raise HTTPException(status_code=404, detail="Nenhum cliente cadastrado")

    return clientes

@router.get("/clientes/auditoria")
def listar_clientes_auditor(cliente_id: int | None = None, db: Session = Depends(get_raizes_db), usuario_atual: Usuario = Depends(administrador)):

    if cliente_id:
         return db.query(Cliente).filter(Cliente.id == cliente_id).first()

    clientes = db.query(Cliente).all()

    if not clientes:
        raise HTTPException(status_code=404, detail="Nenhum cliente cadastrado")

    return clientes

    
@router.get("/clientes/{cliente_id}")
def listar_clientes_id(cliente_id: int, db: Session = Depends(get_raizes_db)):
        
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    return {

        "id": cliente.id,
        "Cliente": cliente.nome,
        "Email": email_anonimo(cliente.email),
        "tel": tel_anonimo(cliente.tel),
        "Ativo": cliente.ativo

    }


@router.post("/clientes")
def criar_cliente(cliente: Cria_Cliente, db: Session = Depends(get_raizes_db)):

    if not cliente.lgpd:
        raise HTTPException(status_code=400, detail="É necessário aceitas as condições de privacidade")
    
    novo_cliente = Cliente(
        nome=cliente.nome, 
        email=cliente.email, 
        tel=cliente.tel,
        lgpd = cliente.lgpd
    )

    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)

    return  {

        "id": novo_cliente.id,
        "nome": novo_cliente.nome,
        "email": email_anonimo(novo_cliente.email),
        "tel": tel_anonimo(novo_cliente.tel),
        "ativo": novo_cliente.ativo
        
    }


@router.delete("/clientes/{cliente_id}")
def deletar_cliente(cliente_id: int, db:Session=Depends(get_raizes_db)):
    cliente =  db.query(Cliente).filter(Cliente.id == cliente_id).first()

    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    dado_cliente = {"nome": cliente.nome} 

    cliente.ativo = False

    db.commit()
    db.refresh(cliente)

    return {"mensagem": "Cliente removido",
            "cliente": dado_cliente}

