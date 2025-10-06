from __future__ import annotations

from datetime import datetime
from typing import Iterable, Iterator, Optional
from src.domain.entities import Post
from src.domain.ports import PostRepository
from src.adapters.db.models.post import PostModel
from src.utils.slugify import slugify

def _to_entity(m: PostModel) -> Post:
    return Post(
        id=m.id,
        title=m.title,
        slug=m.slug,
        content=m.content,
        author=m.author,
        published=m.published,
        created_at=m.created_at,
        updated_at=m.updated_at,
    )

class PeeweePostRepository(PostRepository):
    def create(self, *, title: str, content: str, author: str, published: bool) -> Post:
        now = datetime.utcnow()
        base_slug = slugify(title)
        slug = base_slug
        i = 1
        while PostModel.select().where(PostModel.slug == slug).exists():
            i += 1
            slug = f"{base_slug}-{i}"
        m = PostModel.create(
            title=title, slug=slug, content=content, author=author,
            published=published, created_at=now, updated_at=now
        )
        return _to_entity(m)

    def get(self, post_id: int) -> Optional[Post]:
        m = PostModel.get_or_none(PostModel.id == post_id)
        return _to_entity(m) if m else None

    def get_by_slug(self, slug: str) -> Optional[Post]:
        m = PostModel.get_or_none(PostModel.slug == slug)
        return _to_entity(m) if m else None

    def list(self, *, limit: int = 50, offset: int = 0, published: bool | None = None) -> Iterable[Post]:
        q = PostModel.select().order_by(PostModel.created_at.desc())
        if published is not None:
            q = q.where(PostModel.published == published)
        def _gen() -> Iterator[Post]:
            for m in q.limit(limit).offset(offset):
                yield _to_entity(m)
        return _gen()

    def update(self, post_id: int, *, title: str | None = None, content: str | None = None, author: str | None = None, published: bool | None = None) -> Optional[Post]:
        m = PostModel.get_or_none(PostModel.id == post_id)
        if not m:
            return None
        changed = False
        if title is not None and title != m.title:
            m.title = title
            new_slug = slugify(title)
            base = new_slug
            i = 1
            while PostModel.select().where((PostModel.slug == new_slug) & (PostModel.id != m.id)).exists():
                i += 1
                new_slug = f"{base}-{i}"
            m.slug = new_slug
            changed = True
        if content is not None:
            m.content = content; changed = True
        if author is not None:
            m.author = author; changed = True
        if published is not None:
            m.published = published; changed = True
        if changed:
            m.updated_at = datetime.utcnow()
            m.save()
        return _to_entity(m)

    def delete(self, post_id: int) -> bool:
        deleted = PostModel.delete().where(PostModel.id == post_id).execute()
        return deleted > 0
