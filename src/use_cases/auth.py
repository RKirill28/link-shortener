from datetime import timezone, datetime
from uuid import UUID

from src.services.hasher import Hasher
from src.schemas.auth import CreateAuthor
from src.db.repos.author import AuthorRepository

from sqlalchemy.exc import IntegrityError


class InvalidCredentials(Exception):
    """Неправильные реквизиты для входа"""


class UsernameIsAlreadyTaken(Exception):
    """Такой username уже занят"""


class RefreshTokenHasExpired(Exception):
    """Refresh токен истек"""


class NoRefreshToken(Exception):
    """Автор не имеет Refresh токена"""


UserId = int


class AuthenticateUserUseCase:
    def __init__(self, author_repo: AuthorRepository) -> None:
        self.author_repo = author_repo

    async def execute(self, username: str, password: str) -> UserId:
        user = await self.author_repo.get_by_username(username)
        if not user:
            raise InvalidCredentials()

        check_password = Hasher.verify_password(password, user.password)
        if not check_password:
            raise InvalidCredentials()
        return user.id


class RegisterUserUseCase:
    def __init__(self, author_repo: AuthorRepository) -> None:
        self.author_repo = author_repo

    async def execute(self, username: str, password: str) -> UserId:
        password = Hasher.hash_password(password)
        try:
            new = await self.author_repo.create(
                CreateAuthor(username=username, password=password)
            )
        except IntegrityError:
            raise UsernameIsAlreadyTaken()
        return new.id


class RefreshTokenUseCase:
    def __init__(self, author_repo: AuthorRepository) -> None:
        self.author_repo = author_repo

    async def execute(self, cookie_refresh_token: UUID) -> UserId:
        author = await self.author_repo.get_by_refresh_token(cookie_refresh_token)
        if not author.expires_token:
            raise NoRefreshToken
        else:
            token_expires = author.expires_token.replace(tzinfo=timezone.utc)
            if token_expires <= datetime.now(tz=timezone.utc):
                raise RefreshTokenHasExpired
            return author.id
