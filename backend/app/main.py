"""AI小浩 后端入口。

架构：FastAPI（BFF 网关 + Harness 外壳 + 安全 + 可观测）。
AI 编排走 Dify（外部），本服务封装调用 + Harness 三层质量管控。
详见 docs/prd/ 第三章、.claude/rules/ 三层规则。

本地启动：cd backend && uvicorn app.main:app --reload --port 8000
验证：访问 http://localhost:8000/health → {"status":"ok",...}
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import admin, chat
from app.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动：初始化 DB 连接池、Redis 等（TODO Task 1）
    yield
    # 关闭：释放资源（TODO）


app = FastAPI(
    title=f"{settings.app_name} API",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO 上线锁定 D6 宿主域名
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/api/v1")
app.include_router(admin.router, prefix="/api/v1/admin")


@app.get("/health")
async def health():
    """健康检查。docker compose up 后访问 /health 验证链路。"""
    return {"status": "ok", "app": settings.app_name}
