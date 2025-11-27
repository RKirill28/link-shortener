from pydantic import BaseModel


class CreateSchemeBaseModel(BaseModel):
    pass


class UpdateSchemeBaseModel(BaseModel):
    id: int
