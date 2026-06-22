from datetime import datetime
from sqlalchemy import (
    String, Float, ForeignKey, DateTime, func
)
from sqlalchemy.orm import (
    DeclarativeBase, Mapped, mapped_column, relationship
)


class Base(DeclarativeBase):
    """Classe base da qual todos os modelos herdam."""
    pass


class Loja(Base):
    __tablename__ = "lojas"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), nullable=False)
    dominio: Mapped[str] = mapped_column(String(120), nullable=False)

    # Uma loja tem muitos produtos (lado "um" do relacionamento 1-para-muitos)
    produtos: Mapped[list["Produto"]] = relationship(back_populates="loja")


class Categoria(Base):
    __tablename__ = "categorias"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(80), nullable=False)

    produtos: Mapped[list["Produto"]] = relationship(back_populates="categoria")


class Produto(Base):
    __tablename__ = "produtos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(200), nullable=False)

    # Chaves estrangeiras: ligam o produto a uma loja e a uma categoria
    loja_id: Mapped[int] = mapped_column(ForeignKey("lojas.id"))
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.id"))

    # Lado "muitos" -> "um": cada produto pertence a uma loja e uma categoria
    loja: Mapped["Loja"] = relationship(back_populates="produtos")
    categoria: Mapped["Categoria"] = relationship(back_populates="produtos")

    # Um produto tem muitos preços históricos e muitos cliques
    precos: Mapped[list["PrecoHistorico"]] = relationship(back_populates="produto")
    cliques: Mapped[list["Clique"]] = relationship(back_populates="produto")


class PrecoHistorico(Base):
    __tablename__ = "precos_historico"

    id: Mapped[int] = mapped_column(primary_key=True)
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"))
    preco: Mapped[float] = mapped_column(Float, nullable=False)
    coletado_em: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    produto: Mapped["Produto"] = relationship(back_populates="precos")


class Clique(Base):
    __tablename__ = "cliques"

    id: Mapped[int] = mapped_column(primary_key=True)
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"))
    clicado_em: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    produto: Mapped["Produto"] = relationship(back_populates="produto" if False else "cliques")
