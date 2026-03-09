from pydantic import BaseModel


class LinkCreateScheme(BaseModel):
    original: str = "https://example.com/"
    code: str = ""
    author_id: int


class LinkReadScheme(BaseModel):
    id: int
    original: str
    code: str


class LinkUpdateScheme(BaseModel):
    id: int
    code: str


class ShortLinkResponse(BaseModel):
    short_link: str
    code: str
    host: str
