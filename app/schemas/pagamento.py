from pydantic import BaseModel, ConfigDict

class CriaPagamento(BaseModel):
    pedido_id: int
    forma_pagamento: str

class RespostaPagamento(BaseModel):
    id: int
    pedido_id: int
    valor: float
    forma_pagamento: str
    status: str
    transacao_id: str
    mensagem: str

    model_config = ConfigDict(from_attributes=True)
