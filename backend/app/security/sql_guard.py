"""SQL 安全校验。对应 constraints.md C-05、PRD 6.4 R-34。

仅 SELECT；禁写操作关键词；自动 LIMIT 1000；执行超时 30s（超时在执行层控）。
"""
import re

# 禁止的写操作关键词
FORBIDDEN = re.compile(r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|CREATE|TRUNCATE)\b", re.IGNORECASE)
MAX_ROWS = 1000


def validate_sql(sql: str) -> bool:
    """校验 SQL 是否只读。TODO Task 10 完善参数化/注入防护。"""
    if FORBIDDEN.search(sql):
        return False
    if not sql.strip().lower().startswith("select"):
        return False
    return True


def enforce_limit(sql: str) -> str:
    """用户未指定 LIMIT 时自动追加 LIMIT 1000。TODO Task 10。"""
    return sql
