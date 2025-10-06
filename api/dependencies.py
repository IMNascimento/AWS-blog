from __future__ import annotations

from contextlib import contextmanager
from typing import Generator

from src.adapters.db.base import database
from src.adapters.db.repositories.post_repository import PeeweePostRepository
from src.domain.ports import PostRepository

@contextmanager
def db_session():
    if database.is_closed():
        database.connect(reuse_if_open=True)
    try:
        yield
    finally:
        if not database.is_closed():
            database.close()

def get_post_repo() -> Generator[PostRepository, None, None]:
    with db_session():
        yield PeeweePostRepository()
