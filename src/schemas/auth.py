from pydantic import BaseModel, Field

from datetime import datetime
from uuid import UUID


class CreateAuthor(BaseModel):
    username: str = Field(max_length=32)
    password: str = Field(max_length=64)


class UpdateAuthor(BaseModel):
    id: int
    refresh_token: UUID
    expires_token: datetime | None = None


class CreateAuthorResponse(BaseModel):
    id: int
    username: str


class LoginAuthor(CreateAuthor):
    pass


class LoginAuthorResponse(CreateAuthorResponse):
    pass


class Tokens(BaseModel):
    access: str
    refresh: str
