"""问数 Agent。对应 PRD 7.4、constraints.md C-05。

template_id≠null → 高频模板查询；template_id=null → Supersonic NL2SQL 兜底。
强制注入 tenant_id + project_scope（SQL 层 WHERE project_id IN 授权范围）。
"""


class QueryDataAgent:
    async def run(self, inputs: dict) -> dict:
        """
        TODO Task 10 完整实现：
        - inputs: {query, tenant_id, project_scope, template_id}
        - 输出 {chart_type, data, summary, detail_url}
        - 禁止纯空表；为二期主动简报预留 query_data(intent_params)
        """
        raise NotImplementedError("Task 10: PRD 6.4 R-30~R-39")
