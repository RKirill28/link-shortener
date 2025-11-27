from typing import Annotated, AsyncGenerator
from fastapi import Depends

from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from src.models import Base

# WARN:if remove this imports then all crashed and tables will not create
from src.models.author import Author
from src.models.link import Link


sqlite_file_name = "database.db"
async_sqlite_url = f"sqlite+aiosqlite:///{sqlite_file_name}"
sync_sqlite_url = f"sqlite:///{sqlite_file_name}"

async_engine = create_async_engine(async_sqlite_url, echo=True)
sync_engine = create_engine(sync_sqlite_url, echo=True)

AsyncSessionMaker = async_sessionmaker(
    async_engine, expire_on_commit=False, autoflush=False
)


def create_all():
    # with sync_engine.begin() as _: # autocommited if no errors
    Base.metadata.create_all(bind=sync_engine)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionMaker() as session:
        try:
            yield session
        except:
            await session.rollback()
            raise
        else:
            await session.commit()


SessionDep = Annotated[AsyncSession, Depends(get_session)]
