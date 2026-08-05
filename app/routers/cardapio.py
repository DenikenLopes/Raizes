from fastapi import APIRouter
router = APIRouter()

@router.get("/cardapio")
def lista_cardapio():
    return [{
        "nome": "Cuscuz Completo",
        "categoria": "Café da Manhã"
    },
    {
        "nome": "Tapioca de Queijo",
        "categoria": "Lanche"

    }]