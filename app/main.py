from fastapi import FastAPI
from app.routers import produtos
from app.routers import clientes
from app.routers import unidades
from app.routers import cardapio
from app.routers import pedidos
from app.routers import itens_pedido
from app.routers import usuarios
from app.routers import pagamentos
from app.routers import estoques

app = FastAPI()

@app.get("/")
def home():
    return {
        "empresa": "Raízes do nordeste",
        "mensagem": "Api Funcionando"
    }

@app.get("/sobre")
def sobre():
    return {
        "franquia": "Raízes do Nordeste - Acre",
        "segmento": "Lanchonetes"
    }

app.include_router(unidades.router, tags=["UNIDADES"])
app.include_router(produtos.router, tags=["PRODUTOS"])
app.include_router(clientes.router, tags=["CLIENTES"])
app.include_router(cardapio.router, tags=["CARDÁPIO"])
app.include_router(pedidos.router, tags=["PEDIDOS"])
app.include_router(itens_pedido.router, tags=["ITENS PEDIDO"])
app.include_router(usuarios.router, tags=["USUÁRIOS"])
app.include_router(pagamentos.router, tags=["PAGAMENTOS"])
app.include_router(estoques.router, tags=["ESTOQUES"])