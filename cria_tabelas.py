from app.database import engine
from app.database import Base

from app.models.produto import Produto
from app.models.cliente import Cliente
from app.models.unidade import Unidade
from app.models.estoque import Estoque
from app.models.pedido import Pedido
from app.models.item_pedido import ItemPedido
from app.models.usuario import Usuario
from app.models.pagamento import Pagamento


Base.metadata.create_all(bind=engine)

print("TABELA NO BANCO CRIADA")

# bash: python cria_tabelas.py