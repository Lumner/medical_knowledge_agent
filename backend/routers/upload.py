from fastapi import APIRouter

router = APIRouter()

@router.post("/upload")
async def upload_file():
    return {"message": "upload endpoint placeholder"}

@router.get("/upload/status")
async def upload_status():
    return {"files": []}
