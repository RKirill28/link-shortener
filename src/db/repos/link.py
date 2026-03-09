from typing import Sequence
from sqlalchemy import select
from src.db.base_repo import BaseRepository
from src.db.exceptions import DoesNotExistError
from src.schemas.link import LinkCreateScheme, LinkUpdateScheme
from src.models.link import Link


class LinkRepository(BaseRepository[Link, LinkCreateScheme]):
    model = Link

    async def update(self, scheme: LinkUpdateScheme) -> Link:
        link = await self.session.get(self.model, scheme.id)
        if link is None:
            raise DoesNotExistError(f"Link with {scheme.id} id dont exists.")
        link.code = scheme.code
        return link

    async def get_all_by_author_id(self, author_id: int) -> Sequence[Link]:
        stmt = select(self.model).where(self.model.author_id == author_id)
        res = await self.session.execute(stmt)
        return res.scalars().all()
