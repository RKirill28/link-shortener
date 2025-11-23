from fastapi import APIRouter

from src.db.worker import SessionDep


router = APIRouter(prefix="/api")


@router.get("/short")
async def short(link: str, session: SessionDep):
    return {"ok": link}
