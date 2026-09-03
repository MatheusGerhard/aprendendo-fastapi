from fastapi import APIRouter

router = APIRouter(prefix='/todo', tags=['todo'])

@router.get('/')
async def index():
    return "Hello Shark"