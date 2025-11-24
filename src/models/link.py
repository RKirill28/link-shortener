from .base import Base

from sqlalchemy.orm import Mapped, relationship, mapped_column


class Link(Base):
    __tablename__ = "links"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(primary_key=True)
    original: Mapped[str]
    shorted: Mapped[str]

    author_id: Mapped[int] = mapped_column(foreign_key="author.id")
    author: Mapped["Author"] = relationship(back_populates="links")
