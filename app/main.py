"""
FastAPI 应用入口

创建应用实例，注册路由、中间件和生命周期事件。
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import chat


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理（启动/关闭时的初始化与清理）"""
    # 启动时：初始化数据库连接、Redis 连接等
    yield
    # 关闭时：释放资源


app = FastAPI(
    title="AI Chart Backend",
    description="AI 流式对话后端服务",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(chat.router)


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "ok"}
