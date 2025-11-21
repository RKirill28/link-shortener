from fastapi import APIRouter


router = APIRouter(prefix='/api')

@router.get('/short')
async def short(link: str):
    return {'ok': link}
