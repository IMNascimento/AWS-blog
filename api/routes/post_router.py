from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, status
from api.schemas.post_schema import PostIn, PostOut, PostUpdate
from api.dependencies import get_post_repo
from src.application.post.use_cases import (
    CreatePostService, GetPostService, GetBySlugService,
    ListPostsService, UpdatePostService, DeletePostService
)
from src.domain.ports import PostRepository

router = APIRouter(prefix="/posts", tags=["posts"])


@router.post("/", response_model=PostOut, status_code=status.HTTP_201_CREATED)
def create_post(payload: PostIn, repo: PostRepository = Depends(get_post_repo)) -> PostOut:
    post = CreatePostService(repo).execute(
        title=payload.title, content=payload.content, author=payload.author, published=payload.published
    )
    return PostOut.model_validate(post)  

@router.get("/{post_id}", response_model=PostOut)
def get_post(post_id: int, repo: PostRepository = Depends(get_post_repo)) -> PostOut:
    post = GetPostService(repo).execute(post_id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return PostOut.model_validate(post)  

@router.get("/by-slug/{slug}", response_model=PostOut)
def get_post_by_slug(slug: str, repo: PostRepository = Depends(get_post_repo)) -> PostOut:
    post = GetBySlugService(repo).execute(slug)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return PostOut.model_validate(post)  

@router.get("/", response_model=list[PostOut])
def list_posts(
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    published: bool | None = Query(default=None),
    repo: PostRepository = Depends(get_post_repo),
) -> list[PostOut]:
    posts = list(ListPostsService(repo).execute(limit=limit, offset=offset, published=published))
    return [PostOut.model_validate(p) for p in posts]  

@router.patch("/{post_id}", response_model=PostOut)
def update_post(post_id: int, payload: PostUpdate, repo: PostRepository = Depends(get_post_repo)) -> PostOut:
    updated = UpdatePostService(repo).execute(
        post_id, title=payload.title, content=payload.content, author=payload.author, published=payload.published
    )
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return PostOut.model_validate(updated)

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, repo: PostRepository = Depends(get_post_repo)) -> None:
    ok = DeletePostService(repo).execute(post_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    return None
