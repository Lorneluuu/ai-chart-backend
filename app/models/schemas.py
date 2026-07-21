"""
数据模型定义

使用 Pydantic 定义请求和响应的数据结构。
"""

from typing import Optional

from pydantic import BaseModel


class ChatRequest(BaseModel):
    """对话请求模型"""

    # 用户输入的 prompt
    prompt: str
    # 可选的 session_id，用于关联历史对话
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    """对话响应模型"""

    # 本次对话的 session_id
    session_id: str
    # AI 回复内容
    content: str
