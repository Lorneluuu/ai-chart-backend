"""
配置管理模块

使用 pydantic-settings 从 .env 文件加载环境变量，提供全局配置单例。
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置"""

    # Ollama 大模型配置
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "qwen2.5:7b"

    # Redis 缓存配置
    redis_host: str = "localhost"
    redis_port: int = 6379

    # ChromaDB 向量数据库配置
    chroma_persist_dir: str = "./chroma_data"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


# 全局配置单例
settings = Settings()
