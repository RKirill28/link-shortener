from sqlmodel import SQLModel, Field, Relationship

from models.link import Link


class Author(SQLModel, table=True):
    id: int = Field(primary_key=True)
    links: list['Link'] = Relationship(back_populates='author')
