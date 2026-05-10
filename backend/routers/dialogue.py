from fastapi import APIRouter

router = APIRouter()

@router.post("/dialogue/chat")
async def chat(message: str, session_id: str = "default"):
    return {"reply": "", "session_id": session_id}

@router.get("/dialogue/history")
async def get_history(session_id: str = "default"):
    return {"history": []}
