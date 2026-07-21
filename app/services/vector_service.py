"""
ChromaDB 向量数据库服务

负责对话内容的向量化存储与检索。
"""

import chromadb

from app.config import settings


class VectorService:
    """向量数据库服务"""

    def __init__(self):
        self.persist_dir = settings.chroma_persist_dir

    async def save_conversation(self, session_id: str, prompt: str, response: str) -> None:
        """
        保存对话记录到向量数据库

        Args:
            session_id: 会话 ID
            prompt: 用户输入
            response: AI 回复
        """
        pass

    async def search_history(self, session_id: str, query: str) -> list[str]:
        """
        根据 session_id 检索历史对话内容

        Args:
            session_id: 会话 ID
            query: 查询内容

        Returns:
            匹配到的历史对话内容列表
        """
        pass
