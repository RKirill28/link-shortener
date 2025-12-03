from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException

from urllib.parse import urlparse

from src.routers.auth import get_user_id
from src.schemas.link import ShortLinkResponse
from src.db.worker import SessionDep
from src.use_cases.short_link_use_case import ShortLinkUseCase

from config import settings


router = APIRouter(prefix="/shorter", tags=["Shorter"])


@router.post("/short")
async def short(
    url: str, session: SessionDep, user_id: Annotated[int, Depends(get_user_id)]
) -> ShortLinkResponse:
    url_parsed = urlparse(url)
    if not url_parsed.netloc or not url_parsed.scheme or not url_parsed:
        raise HTTPException(400, "Invalid URL.")

    short_link_use_case = ShortLinkUseCase(session)
    code = await short_link_use_case.execute(url, user_id)
    return ShortLinkResponse(
        short_link=f"{settings.host}/{code}", code=code, host=settings.host
    )
