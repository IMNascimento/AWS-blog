# BlogCrud — FastAPI + Peewee + PostgreSQL
Estrutura inspirada no  **Hexagonal + DDD** e adicionando **Ruff**, **MyPy** e testes com **pytest**.
O CRUD é de **Blog Post** (entidade `Post`).

## 🧱 Estrutura
```
BlogCrud/
├── api/
│   ├── auth/
│   ├── models/
│   │   └── post_schema.py
│   ├── routes/
│   │   └── post_router.py
│   ├── dependencies.py
│   ├── main.py
│   ├── middleware/
│   ├── settings.py
│   └── tests/
├── src/ 
|   ├── domain/
|   │   ├── entities.py
|   │   ├── ports.py
|   │   └── __init__.py
|   ├── application/
|   │   └── post/
|   │        └── use_cases.py
|   ├── utils/
|   │   ├── slugify.py
|   │   └── __init__.py
|   └──  adapters/
|       ├── clients/
|       ├── db/
|       │   ├── base.py
|       │   ├── init_db.py
|       │   ├── models/
|       │   │   └── post.py
|       │   └── repositories/
|       │       └── post_repository.py
|       └── grpc/
├── scripts/
|   ├── test_db.py
│   └── generate_docs.py
├── docs/
├── uploads/
├── requirements.txt
├── pyproject.toml
├── README.md
└── .env.example
```

## 🚀 Rodando
1. Crie `.env` a partir de `.env.example`.
2. Suba o Postgres:
   ```bash
   docker compose up -d db
   ```
3. Ambiente local:
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   uvicorn api.main:app --reload --port ${PORT:-8000}
   ```
4. Docs: <http://localhost:8000/docs>

## 🔍 Qualidade
```bash
ruff check . && ruff format .
mypy .
pytest -q --maxfail=1 --disable-warnings --cov=.
```

## 🧩 Notas
- Tabelas são criadas no startup (idempotente).
- Slug é gerado automaticamente a partir do título e é único.
- Repositório segue **Port (domain)** e **Adapter (peewee)**.

- Execução de modulo
```bash
python -m  scripts.test_db.py
```
