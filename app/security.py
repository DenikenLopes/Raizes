from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer

pwd_context = CryptContext(

    schemes=["bcrypt"],
    deprecated = "auto"

)

schema_Aut = OAuth2PasswordBearer(tokenUrl="/login")

def gera_hash(senha: str):
    return pwd_context.hash(senha)

def verificar_senha(senha: str, senha_hash: str):
    return pwd_context.verify(senha, senha_hash)