import os

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "your-api-key-here")
DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"

# Embedding 模型（本地 sentence-transformers）
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# ChromaDB 持久化路径
CHROMA_DB_PATH = "./backend/vector_store/chroma_db"

# 支持的文件格式
SUPPORTED_EXTENSIONS = {".pdf", ".md", ".txt", ".docx"}

# LLM 模型
LLM_MODEL = "deepseek-chat"
