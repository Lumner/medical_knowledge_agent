from fastapi import APIRouter

router = APIRouter()

@router.post("/rag/index")
async def rag_index():
    return {"indexed": 0, "chunks": 0}

@router.post("/rag/query")
async def rag_query(question: str):
    return {"answer": "", "citations": []}

@router.get("/rag/status")
async def rag_status():
    return {"indexed": 0, "chunks": 0}
