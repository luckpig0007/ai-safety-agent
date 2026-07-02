"""门控层（终局）：AI 声称完成时的验收。治"笨"第三道防线。

对应 .claude/rules/gatekeep.md G-08~G-11。
无效输出不算"完成"交付，不通过则转兜底。
"""


def gate_hazard(output: dict) -> bool:
    """G-08: ≥1 条隐患 或 明确"未发现"/"图片不清晰"。TODO Task 5"""
    return True


def gate_query_data(output: dict) -> bool:
    """G-09: 返回数据 或 "查不到+改问建议"。禁止纯空表。TODO Task 5"""
    return True


def gate_query_doc(output: dict) -> bool:
    """G-10: 答案 + ≥1 来源。无来源不输出。TODO Task 5"""
    return True
