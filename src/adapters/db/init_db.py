from __future__ import annotations

from src.adapters.db.base import database
from src.adapters.db.models.post import PostModel

def init_db() -> None:
    try:
        if database.is_closed():
            database.connect(reuse_if_open=True)
        database.create_tables([PostModel], safe=True)
    except Exception as e:
        print(f"Erro ao inicializar banco: {e}")
        raise