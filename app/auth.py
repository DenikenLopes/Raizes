from datetime import datetime, timedelta, timezone
from jose import jwt

SECRET_KEY = "chave_secreta_api_uninter"

JW_ALGORITIMO = "HS256"

TOKEN_EXPIRA = 30



def criar_token(dados: dict):
    dados = dados.copy()

    expira = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_EXPIRA)

    dados.update({"exp": expira})

    token = jwt.encode(

        dados,
        SECRET_KEY,
        algorithm=JW_ALGORITIMO

    )

    return  token