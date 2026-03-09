from dataclasses import dataclass

from src.db.repos.link import LinkRepository
from src.services.gen_short_code_service import GeneratorCodeService
from src.schemas.link import LinkCreateScheme, LinkUpdateScheme


@dataclass(frozen=True)
class Link:
    original: str
    short_code: str


class ShortLinkUseCase:
    def __init__(self, link_repo: LinkRepository):
        self.link_repo = link_repo

    async def execute(self, url: str, author_id: int) -> str:
        link = await self.link_repo.create(
            scheme=LinkCreateScheme(original=url, author_id=author_id),
        )
        code = GeneratorCodeService.generate_code(link.id)

        await self.link_repo.update(LinkUpdateScheme(id=link.id, code=code))
        await self.link_repo.session.commit()

        return code
