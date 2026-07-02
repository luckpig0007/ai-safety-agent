"""Dify 调用封装。Dify 是可替换的 AI 编排层（外部），本层隔离其 API 细节。

对应 PRD 第三章 3.3（Dify Workflow 保留 + Harness 外壳自研）。
"""
import httpx

from app.config import settings


class DifyClient:
    """封装 Dify Workflow / LLM 节点调用。TODO Task 1/2 接入。"""

    def __init__(self) -> None:
        self.base_url = settings.dify_base_url
        self.api_key = settings.dify_api_key

    async def run_workflow(self, inputs: dict, user: str) -> dict:
        """调 Dify Workflow，返回结构化结果。TODO"""
        async with httpx.AsyncClient() as client:
            # TODO: POST {base_url}/workflows/run，带 Authorization: Bearer {api_key}
            raise NotImplementedError("Task 1/2: 接入 Dify Workflow API")
