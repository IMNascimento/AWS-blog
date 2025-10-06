from __future__ import annotations

from typing import Iterable, Optional
from src.domain.entities import Post
from src.domain.ports import PostRepository

class CreatePostService:
    def __init__(self, repo: PostRepository) -> None:
        self.repo = repo
    def execute(self, *, title: str, content: str, author: str, published: bool) -> Post:
        return self.repo.create(title=title, content=content, author=author, published=published)

class GetPostService:
    def __init__(self, repo: PostRepository) -> None:
        self.repo = repo
    def execute(self, post_id: int) -> Optional[Post]:
        return self.repo.get(post_id)

class GetBySlugService:
    def __init__(self, repo: PostRepository) -> None:
        self.repo = repo
    def execute(self, slug: str) -> Optional[Post]:
        return self.repo.get_by_slug(slug)

class ListPostsService:
    def __init__(self, repo: PostRepository) -> None:
        self.repo = repo
    def execute(self, *, limit: int = 50, offset: int = 0, published: bool | None = None) -> Iterable[Post]:
        return self.repo.list(limit=limit, offset=offset, published=published)

class UpdatePostService:
    def __init__(self, repo: PostRepository) -> None:
        self.repo = repo
    def execute(self, post_id: int, *, title: str | None = None, content: str | None = None, author: str | None = None, published: bool | None = None) -> Optional[Post]:
        return self.repo.update(post_id, title=title, content=content, author=author, published=published)

class DeletePostService:
    def __init__(self, repo: PostRepository) -> None:
        self.repo = repo
    def execute(self, post_id: int) -> bool:
        return self.repo.delete(post_id)
