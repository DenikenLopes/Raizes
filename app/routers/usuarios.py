from app.models.usuario import Usuario
from app.schemas.usuario import CriaUsuario, RespostaUsuario, AtualizaUsuario, AtualizaUsuarioAdmin

from app.auth_usuario import obter_usuario_atual
from app.auth import criar_token
from app.security import verificar_senha
from app.database import get_raizes_db
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException
from app.security import gera_hash
from fastapi.security import OAuth2PasswordRequestForm
from app.auth_usuario import administrador, equipe

from fastapi import APIRouter
router = APIRouter()

@router.get("/usuario/auditoria")
def listar_Usuario(usuario_id: int | None = None, db: Session = Depends(get_raizes_db), usuario_atual: Usuario = Depends(administrador)): # usuario_atual: Usuario = Depends(administrador)

    if usuario_id:
         return db.query(Usuario).filter(Usuario.id == usuario_id).first()

    usuario = db.query(Usuario).all()

    if not usuario:
        raise HTTPException(status_code=404, detail="Nenhum usuario cadastrado")

    return usuario


@router.post("/usuario", response_model=RespostaUsuario, status_code = 201 )
def Criar_Usuario(usuario: CriaUsuario, db: Session=Depends(get_raizes_db)):

    exite_usuario = db.query(Usuario).filter(Usuario.email == usuario.email).first()

    if exite_usuario:
        raise HTTPException(status_code=400, detail="Email já existe") 


    novo_usuario = Usuario(

        nome = usuario.nome,
        email = usuario.email,
        perfil = usuario.perfil.value,
        senha_hash = gera_hash(usuario.senha),
        ativo = True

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
    
    if not usuario.ativo:
        raise HTTPException(status_code=403, detail="Usuário está desativado")
    
    
    if not verificar_senha(login.password, usuario.senha_hash):
        raise HTTPException(status_code=401, detail="credenciais inválida")
     
    
    token = criar_token({"sub": usuario.email})

    return {
        
        "Usuário": usuario.nome,
        "access_token": token,
        "token_type": "bearer"

    }

@router.delete("/usuarios/{usuario_id}")
def desativar_usuario(usuario_id: int, db: Session = Depends(get_raizes_db), usuario_atual: Usuario = Depends(administrador)):
    
    usuario = (db.query(Usuario).filter(Usuario.id == usuario_id, Usuario.ativo == True).first())

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    usuario.ativo = False

    db.commit()
    db.refresh(usuario)

    return {
        "mensagem": "Usuário desativado com sucesso",
        "usuario_id": usuario.id
    }


@router.put("/usuarios/{usuario_id}", response_model=RespostaUsuario)
def atualizar_usuario_admin(usuario_id: int, dados: AtualizaUsuarioAdmin, db: Session = Depends(get_raizes_db), 
                            usuario_atual: Usuario = Depends(administrador)):
    
    usuario = (db.query(Usuario).filter(Usuario.id == usuario_id).first())

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")

    email = (db.query(Usuario).filter(Usuario.email == dados.email, Usuario.id != usuario_id).first())

    if email:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado.")

    usuario.nome = dados.nome
    usuario.email = dados.email
    usuario.perfil = dados.perfil.value
    usuario.ativo = dados.ativo

    db.commit()
    db.refresh(usuario)

    return usuario


@router.put("/usuarios/meu", response_model=RespostaUsuario)
def atualizar_meu_usuario(dados: AtualizaUsuario, db: Session = Depends(get_raizes_db), 
                          usuario_atual: Usuario = Depends(obter_usuario_atual)):
   
    email = (db.query(Usuario).filter(Usuario.email == dados.email, Usuario.id != usuario_atual.id).first())

    if email:
        raise HTTPException(
            status_code=400,
            detail="E-mail já cadastrado."
        )

    usuario_atual.nome = dados.nome
    usuario_atual.email = dados.email

    db.commit()
    db.refresh(usuario_atual)

    return usuario_atual


@router.get("/usuario/meu")
def meu_usuario(usuario_atual: Usuario = Depends(obter_usuario_atual)):
    
    return {
        "id": usuario_atual.id,
        "nome": usuario_atual.nome,
        "email": usuario_atual.email,
        "perfil": usuario_atual.perfil
    }




    
    