from __future__ import annotations
from fastapi import FastAPI
from api.settings import settings
from src.adapters.db.init_db import init_db
from api.routes.post_router import router as post_router
from mangum import Mangum


app = FastAPI(title=settings.app_name)

@app.on_event("startup")
def on_startup() -> None:
    init_db()

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

app.include_router(post_router)

handler = Mangum(app)