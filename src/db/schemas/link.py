from pydantic import BaseModel


class LinkScheme(BaseModel):
    id: int | None = None
    original: str
    shorted: str
