from fastapi import APIRouter, HTTPException

from urllib.parse import urlparse

from src.routers.deps import UserIdDap, LinkRepoDap
from src.schemas.link import LinkReadScheme, ShortLinkResponse
from src.use_cases.short_link_use_case import ShortLinkUseCase

from config import settings


router = APIRouter(prefix="/shorter", tags=["Shorter"])


@router.post("/short")
async def short(
    url: str, link_repo: LinkRepoDap, user_id: UserIdDap
) -> ShortLinkResponse:
    url_parsed = urlparse(url)
    if not url_parsed.netloc or not url_parsed.scheme or not url_parsed:
        raise HTTPException(400, "Invalid URL.")

    short_link_use_case = ShortLinkUseCase(link_repo)
    code = await short_link_use_case.execute(url, user_id)

    return ShortLinkResponse(
        short_link=f"{settings.host}/{code}", code=code, host=settings.host
    )


@router.get("/links")
async def links(user_id: UserIdDap, link_repo: LinkRepoDap) -> list[LinkReadScheme]:
    res = await link_repo.get_all_by_author_id(user_id)
    return [
        LinkReadScheme(id=link.id, original=link.original, code=link.code)
        for link in res
    ]
