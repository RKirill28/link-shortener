from typing import override
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.base_repo import BaseRepository
from src.db.exceptions import DoesNotExistError

from src.schemas.link import LinkCreateScheme, LinkUpdateScheme
from src.models.link import Link


class LinkRepository(BaseRepository[Link, LinkCreateScheme]):
    model = Link

    @classmethod
    async def update(cls, session: AsyncSession, scheme: LinkUpdateScheme):
        link = await session.get(cls.model, scheme.id)
        if link is None:
            raise DoesNotExistError(f"Link with {scheme.id} id dont exists.")
        link.code = scheme.code
        return link
