from pydantic import BaseModel

from schemas.link import LinkReadScheme


class AuthorReadScheme(BaseModel):
    links: list[LinkReadScheme]
