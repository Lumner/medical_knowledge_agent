# ═══════════════════════════════════════════
#  学科知识整合智能体系统 — 项目结构
# ═══════════════════════════════════════════
#
# 根目录/
# │
# ├── backend/                          # FastAPI 后端
# │   ├── main.py                       # 应用入口，CORS 配置，路由注册
# │   ├── requirements.txt              # Python 依赖
# │   ├── routers/                      # 路由模块
# │   │   ├── __init__.py
# │   │   ├── upload.py                 # 文件上传路由
# │   │   ├── textbook.py              # 教材解析路由
# │   │   ├── kg.py                     # 知识图谱路由
# │   │   ├── rag.py                    # RAG 问答路由
# │   │   └── dialogue.py               # 多轮对话路由
# │   ├── services/                     # 业务逻辑层
# │   │   ├── __init__.py
# │   │   ├── parser.py                 # 文件解析服务（PDF/MD/TXT/DOCX）
# │   │   ├── extractor.py             # 知识点提取服务
# │   │   ├── integrator.py             # 跨教材整合服务
# │   │   ├── embedder.py               # Embedding 服务
# │   │   └── rag_engine.py             # RAG 引擎
# │   ├── models/                       # 数据模型
# │   │   ├── __init__.py
# │   │   └── schemas.py                # Pydantic 模型定义
# │   ├── utils/                        # 工具函数
# │   │   ├── __init__.py
# │   │   └── config.py                 # 配置管理
# │   └── vector_store/                 # 向量存储（ChromaDB 实例）
# │
# ├── frontend/                         # React + Vite 前端
# │   ├── public/
# │   ├── src/
# │   │   ├── api/                      # API 调用层
# │   │   │   ├── client.js             # axios 实例
# │   │   │   └── endpoints.js          # 各模块 API 封装
# │   │   ├── components/               # UI 组件
# │   │   │   ├── FileUpload/            # 文件上传区
# │   │   │   ├── KnowledgeGraph/        # 知识图谱可视化
# │   │   │   ├── RagQA/                # RAG 问答面板
# │   │   │   ├── Dialogue/             # 多轮对话面板
# │   │   │   ├── IntegrationPanel/     # 整合决策面板
# │   │   │   └── Report/               # 整合报告面板
# │   │   ├── store/                    # 状态管理
# │   │   │   └── useStore.js
# │   │   ├── App.jsx
# │   │   ├── main.jsx
# │   │   └── index.css
# │   ├── index.html
# │   ├── vite.config.js
# │   └── package.json
# │
# ├── docs/                             # 项目文档
# │   ├── 需求分析.md
# │   ├── 系统设计.md
# │   ├── Agent架构说明.md
# │   └── 接口文档.md
# │
# ├── report/                           # 整合报告
# │   └── 整合报告.md
# │
# ├── data/                             # 数据目录
# │   └── textbooks/                     # 教材文件存放（不上传 Git）
# │
# ├── README.md
# ├── requirements.txt
# ├── package.json
# └── docker-compose.yml                # 容器化部署（加分项）
