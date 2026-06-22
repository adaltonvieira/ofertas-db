import os
import sys
from datetime import datetime, timedelta
sys.path.append(os.path.dirname(__file__))

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from models import Base, Loja, Categoria, Produto, PrecoHistorico, Clique

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])


def popular():
    with Session(engine) as s:
        # Evita duplicar se rodar duas vezes
        if s.query(Loja).count() > 0:
            print("Banco ja tem dados. Pulando.")
            return

        # Lojas
        amazon = Loja(nome="Amazon", dominio="amazon.com.br")
        shopee = Loja(nome="Shopee", dominio="shopee.com.br")

        # Categorias
        eletronicos = Categoria(nome="Eletronicos")
        casa = Categoria(nome="Casa")

        # Produtos (ligados a loja e categoria via os objetos)
        p1 = Produto(nome="Fone Bluetooth XYZ", loja=amazon, categoria=eletronicos)
        p2 = Produto(nome="Cafeteira Expresso", loja=amazon, categoria=casa)
        p3 = Produto(nome="Mouse Gamer RGB", loja=shopee, categoria=eletronicos)

        # Historico de precos (varias coletas por produto)
        agora = datetime.now()
        precos = [
            PrecoHistorico(produto=p1, preco=199.90, coletado_em=agora - timedelta(days=2)),
            PrecoHistorico(produto=p1, preco=149.90, coletado_em=agora),
            PrecoHistorico(produto=p2, preco=299.00, coletado_em=agora - timedelta(days=1)),
            PrecoHistorico(produto=p2, preco=279.00, coletado_em=agora),
            PrecoHistorico(produto=p3, preco=89.90,  coletado_em=agora),
        ]

        # Cliques (alguns produtos mais clicados que outros)
        cliques = (
            [Clique(produto=p1) for _ in range(15)] +
            [Clique(produto=p2) for _ in range(4)] +
            [Clique(produto=p3) for _ in range(9)]
        )

        s.add_all([amazon, shopee, eletronicos, casa, p1, p2, p3] + precos + cliques)
        s.commit()
        print("Dados inseridos com sucesso.")


if __name__ == "__main__":
    popular()
