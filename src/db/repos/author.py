from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.base_repo import BaseRepository
from src.schemas.auth import CreateAuthor
from src.models.author import Author


class AuthorRepository(BaseRepository[Author, CreateAuthor]):
    model = Author

    @classmethod
    async def get_by_username(cls, username: str, session: AsyncSession) -> Author:
        stmt = select(cls.model).where(cls.model.username == username)
        res = await session.execute(stmt)
        return res.scalar_one()
