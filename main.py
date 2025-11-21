from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlmodel import engine_from_config

from db.worker import create_all
from src.routers.shorter import router

import uvicorn

#
# @asynccontextmanager
# async def lifespan(app: FastAPI):
#
#     yield
#

app = FastAPI()
app.include_router(router)

app.on_event('startup')
def on_startup():
    create_all()


if __name__ == '__main__':
    uvicorn.run(app)
