from sqlmodel import ForeignKey, Relationship, SQLModel, Field, table

from models.author import Author


class Link(SQLModel, table=True):
    id: int = Field(primary_key=True)
    original: str
    shorted: str

    author_id: int = Field(foreign_key='author.id')
    author: Author = Relationship(back_populates='links')
