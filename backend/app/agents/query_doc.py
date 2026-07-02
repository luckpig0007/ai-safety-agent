"""问文档 Agent。对应 PRD 7.5、constraints.md C-06。

RAG 检索安全规范知识库，带引用回答。铁律：每条结论必须附来源，无来源不输出。
"""


class QueryDocAgent:
    async def run(self, inputs: dict) -> dict:
        """
        TODO Task 11 完整实现：
        - inputs: {query}
        - 向量检索 + 关键词混合 → Top-K → 生成答案
        - 输出 {answer: markdown, sources: [{doc, section, url}]}
        """
        raise NotImplementedError("Task 11: PRD 6.5 R-40~R-45")
