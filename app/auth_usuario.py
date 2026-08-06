from fastapi import Depends, HTTPException, status
from jose import JWTError, jwt
from sqlalchemy.orm import Session

from app.auth import SECRET_KEY, JW_ALGORITIMO
from app.database import get_raizes_db
from app.models.usuario import Usuario
from app.security import schema_Aut


def obter_usuario_atual(
    token: str = Depends(schema_Aut),
    db: Session = Depends(get_raizes_db)
):
    excecao_credenciais = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Não foi possível validar as credenciais",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[JW_ALGORITIMO]
        )

        email = payload.get("sub")

        if email is None:
            raise excecao_credenciais

    except JWTError:
        raise excecao_credenciais

    usuario = (db.query(Usuario).filter(Usuario.email == email).first())

    if usuario is None:
        raise excecao_credenciais
    
    if not usuario.ativo:
        raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Usuário desativado."
    )

    return usuario


def administrador(usuario_atual: Usuario = Depends(obter_usuario_atual)):

    if usuario_atual.perfil != "Administrador":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acesso permitido apenas para administradores."
        )

    return usuario_atual


def atendente(usuario_atual: Usuario = Depends(obter_usuario_atual)):

    if usuario_atual.perfil != "Atendente":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acesso permitido apenas para atendentes."
        )

    return usuario_atual


def cliente(usuario_atual: Usuario = Depends(obter_usuario_atual)):

    if usuario_atual.perfil != "Cliente":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acesso permitido apenas para clientes."
        )

    return usuario_atual

def equipe(usuario_atual: Usuario = Depends(obter_usuario_atual)):

    perfis = {
        "Administrador",
        "Atendente"
    }

    if usuario_atual.perfil not in perfis:
        raise HTTPException(
            status_code=403,
            detail="Acesso permitido apenas para a equipe."
        )

    return usuario_atual