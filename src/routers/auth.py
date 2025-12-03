from datetime import datetime, timezone, timedelta
import hashlib
from typing import Annotated

from fastapi import APIRouter, Cookie, Depends, HTTPException, Response
import jwt

from src.services.token_service import AccessTokenPayload, JWTToken
from src.schemas.auth import (
    CreateAuthor,
    LoginAuthor,
    LoginAuthorResponse,
)
from src.db.worker import SessionDep
from src.db.repos.author import AuthorRepository

from config import settings


router = APIRouter(prefix="/auth", tags=["Authorization"])


# TODO: service login.py and use login() func for reg and login


def get_user(
    access_token: str | None = Cookie(default=None, alias="access"),
) -> str:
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

    return sub


def get_user_id(sub: Annotated[str, Depends(get_user)]):
    return sub


@router.post("/reg")
async def registration(
    response: Response, reg_scheme: CreateAuthor, session: SessionDep
):
    reg_scheme.password = hashlib.md5(
        (reg_scheme.password + settings.hash_salt).encode()
    ).hexdigest()
    new = await AuthorRepository.create(session, reg_scheme)
    await session.commit()

    tokens = JWTToken.get_tokens(str(new.id))

    response.set_cookie(
        "access", tokens.access_token.token, tokens.access_token.max_age, httponly=True
    )
    # TODO: завершить работу с refresh token
    # response.set_cookie(
    #     "refresh",
    #     refresh_token.token,
    #     refresh_token.max_age,
    #     path="/auth/refresh",
    #     httponly=True,
    # )

    return {"message": "ok"}


@router.post("/login")
async def login(login_scheme: LoginAuthor, session: SessionDep) -> LoginAuthorResponse:
    login_scheme.password = hashlib.md5(
        (login_scheme.password + settings.hash_salt).encode()
    ).hexdigest()
    user = await AuthorRepository.get_by_username(login_scheme.username, session)
    if not user.password == login_scheme.password:
        raise HTTPException(401, "Invalid username or password.")

    return LoginAuthorResponse(id=user.id, username=user.username)

@router.post('/tokens')
async def refresh_tokens(user_id: int, session: SessionDep):
    pass
