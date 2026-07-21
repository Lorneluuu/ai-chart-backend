"""
Redis 缓存服务

负责 Session 管理和对话上下文缓存。
"""

import redis

from app.config import settings


class RedisService:
    """Redis 缓存服务"""

    def __init__(self):
        self.host = settings.redis_host
        self.port = settings.redis_port

    async def set_session(self, session_id: str, data: str, expire: int = 3600) -> None:
        """
        缓存 Session 数据

        Args:
            session_id: 会话 ID
            data: 缓存数据
            expire: 过期时间（秒），默认 1 小时
        """
        pass

    async def get_session(self, session_id: str) -> str | None:
        """
        获取 Session 缓存数据

        Args:
            session_id: 会话 ID

        Returns:
            缓存的数据，不存在则返回 None
        """
        pass
