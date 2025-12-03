from pydantic import BaseModel


class CreateAuthor(BaseModel):
    username: str
    password: str
