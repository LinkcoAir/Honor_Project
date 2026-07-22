"""Swarm Intelligence Engine - 主入口

FastAPI 服务，提供:
- GET  /api/v1/health     - 健康检查
- POST /api/v1/tasks      - 提交新任务
- GET  /api/v1/tasks/{id} - 查询任务状态
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.utils.logger import logger


# ---- 应用生命周期 ----

@asynccontextmanager
async def lifespan(app: FastAPI):
    """服务启动和关闭时的处理"""
    logger.info("Swarm Intelligence Engine 启动中...")
    # TODO: 后续在这里初始化LLM客户端、连接向量数据库等
    yield
    logger.info("Swarm Intelligence Engine 已关闭")


# ---- 创建FastAPI实例 ----

app = FastAPI(
    title="Swarm Intelligence Engine",
    description="面向超长程复杂任务的动态异构群体智能架构",
    version="0.1.0",
    lifespan=lifespan,
)

# 允许跨域访问（开发阶段方便，安全上线后限制为前端域名）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---- 请求/响应模型 ----

class TaskSubmitRequest(BaseModel):
    """提交任务的请求体"""
    intent: str = Field(..., description="用户自然语言意图", min_length=1)


# ---- API 路由 ----

@app.get("/api/v1/health")
async def health_check():
    """健康检查——验证服务是否正常运行"""
    return {"status": "ok", "version": "0.1.0"}


@app.post("/api/v1/tasks")
async def submit_task(request: TaskSubmitRequest):
    """提交新任务"""
    logger.info(f"收到新任务: {request.intent[:100]}...")
    # TODO: 后续在这里实现真正的任务处理逻辑
    return {"message": "任务已接收", "intent": request.intent[:50] + "..."}


@app.get("/api/v1/tasks/{task_id}")
async def get_task_status(task_id: str):
    """查询任务状态"""
    # TODO: 后续实现任务状态查询
    return {"task_id": task_id, "status": "pending"}