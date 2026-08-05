from enum import Enum
from pydantic import BaseModel

class StatusPedido(str, Enum):
    PENDENTE = "Pendente"
    EM_PREPARO = "Em preparo"
    PRONTO = "Pronto"
    ENTREGUE = "Entregue"
    CANCELADO = "Cancelado"

class AtualizarStatus(BaseModel):
    status: StatusPedido

class CanalPedido(str, Enum):
    APP = "APP"
    TOTEM = "TOTEM"
    BALCAO = "BALCAO"
    PICKUP = "PICKUP"
    WEB = "WEB"

class CriarPedido(BaseModel):
    cliente_id: int
    unidade_id: int
    canal_pedido: CanalPedido