"""应用配置：从环境变量读取。本地用 .env（根目录），生产用环境变量。

客户业务库（MySQL）DSN 不固定，走 6.7 数据源接入配置动态注入，不在此处。
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # 应用
    app_name: str = "AI小浩"
    debug: bool = True

    # 平台库（PostgreSQL，存配置/对话历史）
    pg_dsn: str = "postgresql+asyncpg://xiaohao:xiaohao@localhost:5432/xiaohao"

    # 缓存
    redis_url: str = "redis://localhost:6379/0"

    # Dify（AI 编排层，外部）
    dify_base_url: str = "http://localhost/v1"
    dify_api_key: str = ""

    # Supersonic（NL2SQL 兜底）
    supersonic_base_url: str = "http://localhost:9080"

    # 鉴权
    api_key_secret: str = "change-me"


settings = Settings()
