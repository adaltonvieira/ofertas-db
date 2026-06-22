# Ofertas DB — Modelagem relacional com SQLAlchemy + Alembic

Banco de dados relacional de analytics de ofertas, modelado com SQLAlchemy (ORM) e versionado com Alembic (migrations). Demonstra modelagem multi-tabela, chaves estrangeiras, relacionamentos e consultas com JOIN.

## Modelo de dados

Cinco tabelas relacionadas:

- `lojas` — lojas parceiras (Amazon, Shopee...)
- `categorias` — categorias de produto (Eletronicos, Casa...)
- `produtos` — produtos, ligados a uma loja e a uma categoria (FK)
- `precos_historico` — historico de precos por produto (FK)
- `cliques` — registro de cliques por produto (FK)

Relacionamentos: uma loja tem muitos produtos; uma categoria classifica muitos produtos; um produto tem muitos precos e muitos cliques.

## Estrutura

    ofertas-db/
    ├── alembic/             # migrations (versionamento do schema)
    ├── src/
    │   ├── models.py        # modelos SQLAlchemy (as tabelas)
    │   ├── popular.py       # insere dados de exemplo via ORM
    │   └── consultas.py     # consultas com JOIN (SQL e ORM)
    ├── alembic.ini
    └── requirements.txt

## Pré-requisitos

PostgreSQL rodando. Crie o banco e o usuario:

    sudo -u postgres psql -c "CREATE USER adalton WITH PASSWORD 'sua_senha';"
    sudo -u postgres psql -c "CREATE DATABASE ofertas_db OWNER adalton;"

## Como rodar

    git clone https://github.com/adaltonvieira/ofertas-db.git
    cd ofertas-db
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

Crie um arquivo `.env` na raiz:

    DATABASE_URL=postgresql+psycopg://adalton:sua_senha@localhost/ofertas_db

Aplique as migrations, popule e consulte:

    alembic upgrade head
    python src/popular.py
    python src/consultas.py

## Migrations (Alembic)

Gerar uma nova migration apos alterar os modelos:

    alembic revision --autogenerate -m "descricao da mudanca"

Aplicar:

    alembic upgrade head

## Tecnologias

Python, PostgreSQL, SQLAlchemy, Alembic, psycopg, python-dotenv
