from .base import Base

from sqlalchemy.orm import Mapped, relationship, mapped_column


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    links: Mapped[list["Link"]] = relationship(
        back_populates="author", cascade="all, delete-orphan"
    )
