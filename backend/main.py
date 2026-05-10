from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="学科知识整合智能体 API", version="0.1.0")

# ── CORS 配置 ──────────────────────────────────────
origins = [
    "http://localhost:5173",   # Vite 默认端口
    "http://localhost:3000",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── 路由注册 ────────────────────────────────────────
# 临时占位，阶段 2 会填充真实路由
from backend.routers import upload, textbook, kg, rag, dialogue

app.include_router(upload.router, prefix="/api", tags=["upload"])
app.include_router(textbook.router, prefix="/api", tags=["textbook"])
app.include_router(kg.router, prefix="/api", tags=["kg"])
app.include_router(rag.router, prefix="/api", tags=["rag"])
app.include_router(dialogue.router, prefix="/api", tags=["dialogue"])

# ── 健康检查 ────────────────────────────────────────
@app.get("/api/health")
async def health():
    return {"status": "ok", "message": "后端服务正常运行"}

# ── 启动入口 ────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
