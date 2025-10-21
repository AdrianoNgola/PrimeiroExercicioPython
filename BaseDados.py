from sqlalchemy import create_engine, Integer, String, Float, Column
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine('sqlite:///MeuBanco.db')

Sessao = sessionmaker(bind=db)

sessao = Sessao()

Base = declarative_base()

# tabela
class Produdo(Base):
    __tablename__ = 'Produto'

    id = Column('id', Integer, primary_key=True, autoincrement=True)
    produto = Column('produto', String)
    preco = Column('preco', Float)

    def __init__(self,produto, preco):
        self.produto = produto
        self.preco = preco
    

Base.metadata.create_all(bind=db)

#CRUD

prod = Produdo('Coca-Cola', 500)
sessao.add(prod)
sessao.commit()