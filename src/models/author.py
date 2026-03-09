from datetime import datetime
from uuid import UUID

from sqlalchemy import String
from .base import Base

from sqlalchemy.orm import Mapped, relationship, mapped_column


class Author(Base):
    __tablename__ = "authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    password: Mapped[str] = mapped_column(String(32))
    refresh_token: Mapped[UUID | None] = mapped_column(unique=True, default=None)
    expires_token: Mapped[datetime | None] = mapped_column(default=None)

    links: Mapped[list["Link"]] = relationship(
        back_populates="author", cascade="all, delete-orphan"
    )
