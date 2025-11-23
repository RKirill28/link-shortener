from pydantic import BaseModel

from schemas.author import AuthorReadScheme


class LinkCreateScheme(BaseModel):
    original: str
    shorted: str
    author_id: int


class LinkReadScheme(BaseModel):
    id: int
    original: str
    shorted: str
    author_id: int


class LinkReadWithAuthorsScehem(LinkReadScheme):
    author: AuthorReadScheme
