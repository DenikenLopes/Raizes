from pydantic import BaseModel

class CriaUsuario(BaseModel):
    nome: str
    email: str
    perfil: str
    senha: str

class LoginUsuario(BaseModel):
    email: str
    senha: str

