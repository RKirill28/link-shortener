from pydantic import BaseModel


class LinkCreateScheme(BaseModel):
    original: str = "https://example.com/"
    author_id: int


class LinkReadScheme(LinkCreateScheme):
    id: int


class LinkUpdateScheme(BaseModel):
    id: int
    code: str


class ShortLinkResponse(BaseModel):
    short_link: str
    code: str
    host: str
