"""约束层（事前）：AI 行动前的规则。

对应 .claude/rules/constraints.md C-01~C-10。
本模块封装约束数据/校验，供 agents 调用。
"""

# 隐患 10 类枚举（C-04，与巡检单字段共用，消除前端映射坑）
HAZARD_TAXONOMY = [
    "违章操作", "安全防护", "临时用电", "消防管理", "机械设备",
    "脚手架", "模板支架", "管理缺失", "作业环境", "其他",
]

# 意图枚举（C-02，Router 输出）
INTENTS = ["hazard", "query_data", "query_doc", "create_record", "fallback", "clarify"]

# 高频问数模板 ID（PRD 7.2 优先级 3）
QUERY_TEMPLATES = ["1", "7", "8", "9", "10", "11", "12"]  # 2-6 待补全
