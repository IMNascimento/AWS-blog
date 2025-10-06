from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass(slots=True)
class Post:
    id: Optional[int]
    title: str
    slug: str
    content: str
    author: str
    published: bool
    created_at: datetime
    updated_at: datetime
