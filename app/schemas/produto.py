from pydantic import BaseModel

class CriaProduto(BaseModel):
    nome: str
    preco: float

class AtualizaProduto(BaseModel):
    nome: str
    preco: float


