"""
Ollama 大模型调用服务

封装与 Ollama 的交互，支持流式输出。
"""

from typing import AsyncGenerator

import httpx

from app.config import settings


class LLMService:
    """Ollama 大模型服务"""

    def __init__(self):
        self.base_url = settings.ollama_base_url
        self.model = settings.ollama_model

    async def chat_stream(self, prompt: str, context: str = "") -> AsyncGenerator[str, None]:
        """
        流式调用大模型

        Args:
            prompt: 用户输入的 prompt
            context: 历史对话上下文

        Yields:
            大模型返回的文本片段
        """
        pass
