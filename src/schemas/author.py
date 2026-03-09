from pydantic import BaseModel, Field


class CreateAuthor(BaseModel):
    username: str = Field(max_length=32)
    password: str = Field(max_length=32)
