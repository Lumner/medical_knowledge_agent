from fastapi import APIRouter

router = APIRouter()

@router.get("/textbook/list")
async def list_textbooks():
    return {"textbooks": []}

@router.get("/textbook/{textbook_id}/structure")
async def get_structure(textbook_id: str):
    return {}
