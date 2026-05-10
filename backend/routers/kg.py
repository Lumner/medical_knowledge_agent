from fastapi import APIRouter

router = APIRouter()

@router.get("/kg/{textbook_id}")
async def get_graph(textbook_id: str):
    return {"nodes": [], "edges": []}

@router.get("/kg/{textbook_id}/cross")
async def get_cross_graph(textbook_id: str):
    return {"nodes": [], "edges": [], "decisions": []}
