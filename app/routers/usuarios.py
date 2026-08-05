from app.models.usuario import Usuario
from app.schemas.usuario import CriaUsuario, LoginUsuario

from app.auth_usuario import obter_usuario_atual
from app.auth import criar_token
from app.security import verificar_senha
from app.database import get_raizes_db
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException
from app.security import gera_hash
from fastapi.security import OAuth2PasswordRequestForm

from fastapi import APIRouter
router = APIRouter()

@router.post("/usuario")
def Criar_Usuario(usuario: CriaUsuario, db: Session=Depends(get_raizes_db)):

    exite_usuario = db.query(Usuario).filter(Usuario.email == usuario.email).first()

    if exite_usuario:
        raise HTTPException(status_code=400, detail="Email já existe") 


    novo_usuario = Usuario(

        nome = usuario.nome,
        email = usuario.email,
        perfil = usuario.perfil,  #Admim, Atendente, Cliente
        senha_hash = gera_hash(usuario.senha)

    )

    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)

    return novo_usuario


@router.post("/login")
def login(login: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_raizes_db)):
    
    usuario = db.query(Usuario).filter(Usuario.email == login.username).first()

    if not usuario:
        raise HTTPException(status_code=401, detail="credenciais inválida")
    
    if not verificar_senha(login.password, usuario.senha_hash):
        raise HTTPException(status_code=401, detail="credenciais inválida")
    
    token = criar_token({"sub": usuario.email})

    return {
        "access_token": token,
        "token_type": "bearer"

    }

@router.get("/usuario/login")
def meu_usuario(usuario_atual: Usuario = Depends(obter_usuario_atual)):
    
    return {
        "id": usuario_atual.id,
        "nome": usuario_atual.nome,
        "email": usuario_atual.email,
        "perfil": usuario_atual.perfil
    }
    


    
    