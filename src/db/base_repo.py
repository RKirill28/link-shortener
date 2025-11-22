from typing import Type, Sequence
from pydantic import BaseModel

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from models.base import Base
from models.link import Link


class BaseRepository[T: Base, P: BaseModel]:
    model: Type[T]

    @classmethod
    async def create(cls, session: AsyncSession, scheme: P) -> T:
        new = cls.model(
            **scheme.model_dump()
        )
        session.add(new)
        await session.flush()
        return new

    @classmethod
    async def get_by_id(cls, session: AsyncSession, id: int) -> T | None:
        return await session.get(cls.model, id)

    @classmethod
    async def get_all(cls, session: AsyncSession) -> Sequence[T]:
        res = await session.execute(select(cls.model))
        return res.scalars().all()

    @classmethod
    async def remove(cls, session: AsyncSession, id: int) -> None:
        obj = await session.get(cls.model, id)
        if obj:
            await session.delete(obj)




