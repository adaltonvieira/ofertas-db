import os
import sys
sys.path.append(os.path.dirname(__file__))

from sqlalchemy import create_engine, func, select, desc
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from models import Loja, Categoria, Produto, PrecoHistorico, Clique

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])


def cliques_por_loja():
    """JOIN: cliques -> produtos -> lojas. Quantos cliques cada loja recebeu."""
    print("\n== Cliques por loja ==")
    with Session(engine) as s:
        stmt = (
            select(Loja.nome, func.count(Clique.id).label("total_cliques"))
            .join(Produto, Produto.loja_id == Loja.id)
            .join(Clique, Clique.produto_id == Produto.id)
            .group_by(Loja.nome)
            .order_by(desc("total_cliques"))
        )
        for nome, total in s.execute(stmt):
            print(f"{nome}: {total} cliques")


def cliques_por_categoria():
    """JOIN: cliques -> produtos -> categorias. Categoria mais popular."""
    print("\n== Cliques por categoria ==")
    with Session(engine) as s:
        stmt = (
            select(Categoria.nome, func.count(Clique.id).label("total"))
            .join(Produto, Produto.categoria_id == Categoria.id)
            .join(Clique, Clique.produto_id == Produto.id)
            .group_by(Categoria.nome)
            .order_by(desc("total"))
        )
        for nome, total in s.execute(stmt):
            print(f"{nome}: {total} cliques")


def maior_queda_preco():
    """Para cada produto, compara menor e maior preco do historico."""
    print("\n== Queda de preco por produto ==")
    with Session(engine) as s:
        stmt = (
            select(
                Produto.nome,
                func.max(PrecoHistorico.preco).label("maior"),
                func.min(PrecoHistorico.preco).label("menor"),
                (func.max(PrecoHistorico.preco) - func.min(PrecoHistorico.preco)).label("queda"),
            )
            .join(PrecoHistorico, PrecoHistorico.produto_id == Produto.id)
            .group_by(Produto.nome)
            .order_by(desc("queda"))
        )
        for nome, maior, menor, queda in s.execute(stmt):
            print(f"{nome}: de R$ {maior:.2f} para R$ {menor:.2f} (queda de R$ {queda:.2f})")


def navegacao_orm():
    """Mostra a conveniencia do ORM: navegar por objetos sem escrever JOIN."""
    print("\n== Navegacao por objetos (ORM) ==")
    with Session(engine) as s:
        for produto in s.query(Produto).all():
            # produto.loja e produto.categoria sao acessados direto, sem JOIN manual
            print(f"{produto.nome} | loja: {produto.loja.nome} | "
                  f"categoria: {produto.categoria.nome} | "
                  f"cliques: {len(produto.cliques)}")


if __name__ == "__main__":
    cliques_por_loja()
    cliques_por_categoria()
    maior_queda_preco()
    navegacao_orm()
