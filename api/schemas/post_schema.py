from pydantic import BaseModel, Field, ConfigDict

class PostIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)
    author: str = Field(min_length=1, max_length=100)
    published: bool = False

class PostUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    content: str | None = Field(default=None, min_length=1)
    author: str | None = Field(default=None, min_length=1, max_length=100)
    published: bool | None = None

class PostOut(BaseModel):
    id: int
    title: str
    slug: str
    content: str
    author: str
    published: bool

    # CHAVE: habilita leitura via atributos do objeto (entities, ORMs, etc.)
    model_config = ConfigDict(from_attributes=True)
