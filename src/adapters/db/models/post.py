from __future__ import annotations

from datetime import datetime
from peewee import AutoField, BooleanField, CharField, DateTimeField, TextField, Model
from src.adapters.db.base import database
from src.utils.slugify import slugify

class BaseModel(Model):
    class Meta:
        database = database

class PostModel(BaseModel):
    id = AutoField()
    title = CharField(max_length=200)
    slug = CharField(max_length=220, unique=True)
    content = TextField()
    author = CharField(max_length=100)
    published = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.utcnow)
    updated_at = DateTimeField(default=datetime.utcnow)

    def save(self, *args, **kwargs):  # type: ignore[override]
        if not getattr(self, "slug", None):
            self.slug = slugify(self.title)
        self.updated_at = datetime.utcnow()
        return super().save(*args, **kwargs)
