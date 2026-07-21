"""
对话 API 路由

提供 SSE 流式对话端点。
"""

from fastapi import APIRouter, Request
from sse_starlette.sse import EventSourceResponse

from app.models.schemas import ChatRequest
from app.services.chat_service import ChatService

router = APIRouter(prefix="/api/chat", tags=["chat"])

chat_service = ChatService()


@router.post("/stream")
async def chat_stream(request: ChatRequest):
    """
    SSE 流式对话接口

    客户端发起对话请求，服务端通过 SSE 流式返回 AI 回复。
    请求头可携带 session_id 用于关联历史对话上下文。
    """
    pass
