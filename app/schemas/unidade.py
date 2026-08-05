from pydantic import BaseModel

class CriaUnidade(BaseModel):
    nome: str
    cidade: str
    estado: str

class AtualizaUnidade(BaseModel):
    nome: str
    cidade: str
    estado: str