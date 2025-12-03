from dataclasses import dataclass

from sqlalchemy.ext.asyncio import AsyncSession

from src.db.repos.link import LinkRepository
from src.services.gen_short_code_service import GeneratorCodeService
from src.schemas.link import LinkCreateScheme, LinkUpdateScheme


@dataclass(frozen=True)
class Link:
    original: str
    short_code: str


class ShortLinkUseCase:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def execute(self, url: str, author_id: int) -> str:
        link = await LinkRepository.create(
            session=self.session,
            scheme=LinkCreateScheme(original=url, author_id=author_id),
        )
        code = GeneratorCodeService.generate_code(link.id)
        await LinkRepository.update(
            self.session, LinkUpdateScheme(id=link.id, code=code)
        )
        await self.session.commit()
        return code
