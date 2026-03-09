from uuid import UUID
from sqlalchemy import select

from src.db.exceptions import DoesNotExistError
from src.db.base_repo import BaseRepository
from src.schemas.auth import CreateAuthor, UpdateAuthor
from src.models.author import Author


class AuthorRepository(BaseRepository[Author, CreateAuthor]):
    model = Author

    async def get_by_username(self, username: str) -> Author | None:
        stmt = select(self.model).where(self.model.username == username)
        res = await self.session.execute(stmt)
        return res.scalar_one_or_none()

    async def get_by_refresh_token(self, refresh_token: UUID) -> Author:
        stmt = select(self.model).where(self.model.refresh_token == refresh_token)
        res = await self.session.execute(stmt)
        return res.scalar_one()

    async def update(self, update_scheme: UpdateAuthor) -> Author:
        author = await self.session.get(self.model, update_scheme.id)
        if author is None:
            raise DoesNotExistError(f"Link with {update_scheme.id} id dont exists.")

        author.refresh_token = update_scheme.refresh_token
        if update_scheme.expires_token:
            author.expires_token = update_scheme.expires_token

        return author
