#conectando com o banco de dados:
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import DeclarativeBase

DATABASE = "sqlite:///./raizes.db"

engine = create_engine(
    DATABASE, connect_args={"check_same_thread": False}
)


session = sessionmaker(
    autocommit = False,
    autoflush = False,
    bind=engine
)

class Base(DeclarativeBase):
    pass

#abrie e fechar banco
def get_raizes_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

#lembrete de uso:  abrir sessão: "session" e herança:"Base"