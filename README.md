## **RAÍZES DO NORDESTE - API**

API REST desenvolvida com FastAPI, SQLAlchemy e SQLite(PARA TESTE),  
criada para gerenciar a operação da   
rede fictícia de lanchonetes Raízes do Nordeste.  

O sistema permite o gerenciamento de  
clientes, produtos, estoques, unidades,  
pedidos, pagamentos e autenticação de usuários.  

**FUNCIONALIDADES**:  

  -Autenticação com JWT;  
  -Controle de acesso por perfil;  
  -Cadastro de clientes;  
  -Cadastro de usuários;  
  -Cadastro de produtos;  
  -Cadastro de unidades;  
  -Controle de estoque;  
  -Gerenciamento de pedidos;  
  -Gerenciamento de itens do pedido;  
  -Processamento de pagamentos;  
  -Adequação à LGPD;  
  -Auditoria;  
  -Consulta ao cardápio.  

**TECNOLOGIA USADA**:
- Python
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- PostgreSQL (NÃO USADO, SUGESTÃO DE MIGRAÇÃO)
- JWT
- Uvicorn
- Passlib
- Python-Jose

**ESTRUTURA**
```
RAIZES_API/
│
├── app/
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── cliente.py
│   │   ├── estoque.py
│   │   ├── item_pedido.py
│   │   ├── pagamento.py
│   │   ├── pedido.py
│   │   ├── produto.py
│   │   ├── unidade.py
│   │   └── usuario.py
│   │
│   ├── routers/
│   │   ├── cardapio.py
│   │   ├── clientes.py
│   │   ├── estoques.py
│   │   ├── itens_pedido.py
│   │   ├── pagamentos.py
│   │   ├── pedidos.py
│   │   ├── produtos.py
│   │   ├── unidades.py
│   │   └── usuarios.py
│   │
│   ├── schemas/
│   │   ├── cliente.py
│   │   ├── estoque.py
│   │   ├── item_pedido.py
│   │   ├── pagamento.py
│   │   ├── pedido.py
│   │   ├── produto.py
│   │   ├── unidade.py
│   │   └── usuario.py
│   │
│   ├── services/
│   │
│   ├── auth_usuario.py
│   ├── auth.py
│   ├── database.py
│   ├── lgpd.py
│   ├── main.py
│   └── security.py
│
├── cria_tabelas.py
├── requirements.txt
└── .gitignore
```
  
**INSTALAÇÃO**:

Clone o repositório:  
```   git clone https://github.com/DenikenLopes/Raizes.git ```  
Entre na pasta do projeto:  
```   cd Raizes ```  
Crie o ambiente virtual:  
```   python -m venv venv ```  
Ative o ambiente virtual:  
```   venv\Scripts\activate ```  
Instale o requirements:  
```   pip install -r requirements.txt ```  
Execute a aplicação:  
```   uvicorn app.main:app --reload ```  
acesse:
```   http://localhost:8000/docs ```  
ou  
```   http://localhost:8000/docs ```  

**BANCO DE DADOS**:  
  
  DATABASE = "sqlite:///./raizes.db"  
  Por padrão, a aplicação utiliza o SQLite para fins de teste,  
  a proposta é usar um PostgreSQL com Docker
  

  
