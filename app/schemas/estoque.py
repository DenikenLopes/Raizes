from pydantic import BaseModel, Field


class CriaEstoque(BaseModel):
    produto_id: int
    unidade_id: int
    quantidade: int = Field(ge=0)

