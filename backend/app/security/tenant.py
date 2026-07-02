"""租户/项目隔离。对应 constraints.md C-05、PRD 6.4 R-35。

SQL 层强制 WHERE project_id IN (授权范围)，防越权查非授权项目数据。
"""


def inject_project_scope(sql: str, allowed_project_ids: list[str]) -> str:
    """把项目范围硬注入 SQL 的 WHERE 条件。TODO Task 10。"""
    if not allowed_project_ids:
        # 无授权 → 查询必然空，防越权
        return "SELECT 1 WHERE 1=0"
    # TODO: 解析 SQL，注入 WHERE project_id IN (...)
    return sql
