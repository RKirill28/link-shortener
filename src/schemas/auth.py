from pydantic import BaseModel, Field


class CreateAuthor(BaseModel):
    username: str = Field(max_length=32)
    password: str = Field(max_length=32)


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
