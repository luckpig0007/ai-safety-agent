"""意图路由 Agent。对应 PRD 7.2、constraints.md C-02/C-08/C-10。

⚠️ 实测演进备忘（C-10）：当前基于关键词优先级匹配是 v1 过渡，已知过匹配天花板，
演进方向 = qwen-max + 自研语义路由。改规则须防"改A影响B"。
"""


class RouterAgent:
    """调 Dify LLM 节点（轻量模型），输出 {intent, template_id, confidence, reason}。"""

    async def run(self, inputs: dict) -> dict:
        """
        TODO Task 3 完整实现：
        - inputs: {query, has_image}
        - 按优先级匹配（图片类→问文档→问数→越界→不确定）
        - confidence<0.6 → clarify
        - 超时 → 默认 query_data
        """
        raise NotImplementedError("Task 3: PRD 6.1 R-01~R-11")
