import jwt
import uuid

from dataclasses import asdict, dataclass
from datetime import date, datetime, timedelta, timezone
from typing import Any, TypedDict

from config import settings


@dataclass(frozen=True)
class AccessToken:
    token: str
    expires: datetime
    max_age: int

class TokenPayload(TypedDict):
    sub: int
    exp: datetime


@dataclass(frozen=True)
class Tokens:
    access_token: AccessToken
    refresh_token: uuid.UUID


@dataclass(frozen=True)
class AccessTokenPayload:
    user_id: int
    username: str


class JWTToken:
    @classmethod
    def get_tokens(cls, sub: str) -> Tokens:
        expires = cls.get_max_age_date(settings.ACCESS_TOKEN_MAX_AGE_IN_MINUTES)
        data = {"sub": sub, 'exp': expires}

        access_token = AccessToken(
            token=jwt.encode(data, settings.token_secret, algorithm="HS256"),
            max_age=settings.ACCESS_TOKEN_MAX_AGE_IN_MINUTES * 60,
            expires=expires,
        )

        return Tokens(access_token=access_token, refresh_token=uuid.uuid4())

    @classmethod
    def get_max_age_date(cls, minutes: int) -> datetime:
        return datetime.now(timezone.utc) + timedelta(minutes=minutes)

    @staticmethod
    def verify_token(token: str) -> dict[str, Any]:
        return jwt.decode(token, settings.token_secret, ["HS256"])
