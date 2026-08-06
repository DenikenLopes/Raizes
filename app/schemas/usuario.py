from pydantic import BaseModel, ConfigDict
from enum import Enum

class PerfilUsuario(str, Enum):
    ADMINISTRADOR = "Administrador"
    ATENDENTE = "Atendente"
    CLIENTE = "Cliente"

class CriaUsuario(BaseModel):
    nome: str
    email: str
    perfil: PerfilUsuario
    senha: str

class AtualizaUsuario(BaseModel):
    nome: str
    email: str

class AtualizaUsuarioAdmin(BaseModel):
    nome: str
    email: str
    perfil: PerfilUsuario
    ativo: bool

class LoginUsuario(BaseModel):
    email: str
    senha: str

class RespostaUsuario(BaseModel):
    id: int
    nome: str
    email: str
    perfil: str
    ativo: bool

    model_config = ConfigDict(from_attributes=True)