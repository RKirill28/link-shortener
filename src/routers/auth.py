import uuid

from fastapi import APIRouter, Cookie, HTTPException, Response

from src.services.token_service import JWTToken
from src.schemas.auth import (
    CreateAuthor,
    LoginAuthor,
    UpdateAuthor,
)
from src.routers.deps import AuthorRepoDap
from src.db.repos.author import AuthorRepository

from src.use_cases.auth import (
    AuthenticateUserUseCase,
    InvalidCredentials,
    NoRefreshToken,
    RefreshTokenHasExpired,
    RefreshTokenUseCase,
    RegisterUserUseCase,
    UsernameIsAlreadyTaken,
)


router = APIRouter(prefix="/auth", tags=["Authorization"])


# TODO: service login.py and use login() func for reg and login


async def authorizate_user(
    response: Response, author_id: int, author_repo: AuthorRepository
):
    tokens = JWTToken.get_tokens(str(author_id))
    update_author = UpdateAuthor(
        id=author_id,
        refresh_token=tokens.refresh_token.token,
        expires_token=tokens.refresh_token.expires,
    )
    await author_repo.update(update_author)

    response.set_cookie(
        "access", tokens.access_token.token, tokens.access_token.max_age, httponly=True
    )
    response.set_cookie(
        "refresh",
        str(tokens.refresh_token.token),
        tokens.refresh_token.max_age,
        httponly=True,
    )


@router.post("/reg")
async def registration(
    response: Response, author_repo: AuthorRepoDap, create_author: CreateAuthor
):
    try:
        new = await RegisterUserUseCase(author_repo=author_repo).execute(
            create_author.username, create_author.password
        )
    except UsernameIsAlreadyTaken:
        raise HTTPException(409, "The username is already taken!")

    await authorizate_user(response, new, author_repo)

    return {"message": "ok"}


@router.post("/login")
async def login(
    response: Response, login_scheme: LoginAuthor, author_repo: AuthorRepoDap
) -> dict[str, str]:
    try:
        auth_user = await AuthenticateUserUseCase(author_repo).execute(
            login_scheme.username, login_scheme.password
        )
    except InvalidCredentials:
        raise HTTPException(401, "Invalid username or password.")

    # Авторизация - выдача прав для аутентифицированного пользовтаеля
    await authorizate_user(response, auth_user, author_repo)

    return {"message": "ok"}


@router.post("/tokens")
async def refresh_tokens(
    response: Response,
    author_repo: AuthorRepoDap,
    refresh_token: uuid.UUID | None = Cookie(None, alias="refresh"),
):
    if not refresh_token:
        raise HTTPException(401, "No refresh token")

    use_case = RefreshTokenUseCase(author_repo)
    try:
        if author_id := await use_case.execute(refresh_token) is not None:
            await authorizate_user(response, author_id, author_repo)
    except NoRefreshToken:
        raise HTTPException(401, "No refresh token.")
    except RefreshTokenHasExpired:
        raise HTTPException(401, "Refresh token has expired.")

    return {"message": "ok"}
