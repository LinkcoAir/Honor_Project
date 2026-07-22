"""
配置管理模块
从 .env 文件加载配置并验证
"""
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""

    # ============ 大模型 API 配置 ============
    openai_api_key: str = Field(default="", description="OpenAI API密钥")
    openai_base_url: str = Field(default="https://api.openai.com/v1", description="OpenAI API基础URL")
    openai_model: str = Field(default="gpt-4o", description="OpenAI模型名称")

    deepseek_api_key: str = Field(default="", description="DeepSeek API密钥")
    deepseek_base_url: str = Field(default="https://api.deepseek.com/v1", description="DeepSeek API基础URL")
    deepseek_model: str = Field(default="deepseek-chat", description="DeepSeek模型名称")

    local_model_url: str = Field(default="http://localhost:11434/v1", description="本地模型URL")
    local_model_name: str = Field(default="qwen2.5:7b", description="本地模型名称")

    # ============ 服务配置 ============
    host: str = Field(default="0.0.0.0", description="服务监听地址")
    port: int = Field(default=8000, description="服务监听端口")
    debug: bool = Field(default=True, description="调试模式")
    log_level: str = Field(default="INFO", description="日志级别")

    # ============ 存储配置 ============
    chroma_persist_dir: str = Field(default="./data/chroma", description="ChromaDB持久化目录")
    redis_url: str = Field(default="redis://localhost:6379/0", description="Redis连接URL")

    # ============ 智能体配置 ============
    max_agents: int = Field(default=15, description="最大智能体数量")
    max_task_depth: int = Field(default=100, description="任务最大深度")
    context_window_threshold: int = Field(default=80000, description="上下文窗口阈值")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# 创建全局配置实例
settings = Settings()