from pydantic import BaseModel

class Cria_Cliente(BaseModel):
    nome: str
    email: str
    tel: str
    lgpd: bool = False

class Atualiza_Cliente(BaseModel):
    nome: str
    email: str
    tel: str
    