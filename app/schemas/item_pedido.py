from pydantic import BaseModel

class CriaItemPedido(BaseModel):
    pedido_id: int
    produto_id: int
    quantidade: int

    