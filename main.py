from contextlib import asynccontextmanager
from fastapi import FastAPI

from src.db.worker import create_all
from src.routers.shorter import router

import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_all()
    yield


app = FastAPI(lifespan=lifespan)
app.include_router(router)


if __name__ == "__main__":
    uvicorn.run(app)
