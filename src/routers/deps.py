from typing import Annotated
import jwt

from fastapi import Depends, Cookie, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.repos import AuthorRepository, LinkRepository
from src.db.worker import get_session
from src.services.token_service import JWTToken


SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_author_repo(session: SessionDep) -> AuthorRepository:
    return AuthorRepository(session)


def get_link_repo(session: SessionDep) -> LinkRepository:
    return LinkRepository(session)


AuthorRepoDap = Annotated[AuthorRepository, Depends(get_author_repo)]
LinkRepoDap = Annotated[LinkRepository, Depends(get_link_repo)]


def get_user(
    access_token: str | None = Cookie(default=None, alias="access"),
) -> int:
    if access_token is None:
        raise HTTPException(401, "Unauthorized!")

    try:
        verified = JWTToken.verify_token(access_token)
    except jwt.ExpiredSignatureError:
        raise HTTPException(401, "Token expired!")
    except jwt.InvalidTokenError:
        raise HTTPException(401, "Unauthorized!")

    sub = verified.get("sub")
    if not sub:
        raise HTTPException(401, "No token.")
    return int(sub)


UserIdDap = Annotated[int, Depends(get_user)]
