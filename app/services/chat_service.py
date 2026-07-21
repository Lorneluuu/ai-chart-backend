"""
对话核心逻辑服务

整合 LLM、向量数据库、Redis，实现完整的对话流程：
- Session 管理
- 上下文记忆
- 流式对话
"""

from typing import AsyncGenerator

from app.services.llm_service import LLMService
from app.services.redis_service import RedisService
from app.services.vector_service import VectorService


class ChatService:
    """对话核心服务"""

    def __init__(self):
        self.llm_service = LLMService()
        self.vector_service = VectorService()
        self.redis_service = RedisService()

    async def chat(self, prompt: str, session_id: str | None = None) -> AsyncGenerator[str, None]:
        """
        处理对话请求（流式）

        流程：
        1. 判断是否有 session_id，没有则生成
        2. 有 session_id 时，从向量数据库检索历史上下文
        3. 将 prompt + 上下文发送给大模型
        4. 流式返回结果，并保存对话记录

        Args:
            prompt: 用户输入
            session_id: 可选的会话 ID

        Yields:
            SSE 格式的流式数据
        """
        pass
