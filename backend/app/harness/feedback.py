"""反馈层（事后）：AI 输出后、交付用户前的检查。治"笨"第二道防线。

对应 .claude/rules/feedback.md F-01~F-06。
原则：执行与评估分离——本模块只检查，不生成。
"""
from dataclasses import dataclass


@dataclass
class CheckResult:
    passed: bool
    reason: str
    retry_hint: str = ""


# F-01 复述检测
def is_paraphrasing(output: str, query: str) -> bool:
    """输出是否原样/近似复述用户输入。TODO: 字面重叠率 >60% 判定。"""
    return False


# F-02 反问检测
def is_asking_back(output: str) -> bool:
    """输出是否反问用户（"您说的是…吗？"）。TODO: 反问句式匹配。"""
    return False


# F-03 识隐患 JSON 合法性
def check_hazard_json(output: str) -> CheckResult:
    """合法 JSON + has_hazard/hazards/note 齐全 + type 在 10 类枚举。TODO"""
    return CheckResult(True, "占位通过")


# F-04 问数结构化
def check_query_structure(output: str) -> CheckResult:
    """禁止纯空表。TODO"""
    return CheckResult(True, "占位通过")


# F-05 问文档来源
def check_doc_sources(output: str) -> CheckResult:
    """每条结论必须有来源。TODO"""
    return CheckResult(True, "占位通过")


def feedback_check(agent_output: str, query: str, agent_type: str) -> CheckResult:
    """反馈层主入口：先跑通用检测（复述/反问），再按能力分流。"""
    if is_paraphrasing(agent_output, query):
        return CheckResult(False, "复述了用户输入", "禁止复述输入，直接输出结果")
    if is_asking_back(agent_output):
        return CheckResult(False, "反问用户", "禁止反问，直接输出结果")

    checks = {
        "hazard": check_hazard_json,
        "query_data": check_query_structure,
        "query_doc": check_doc_sources,
    }
    if checker := checks.get(agent_type):
        return checker(agent_output)
    return CheckResult(True, "通过")


def fallback(agent_type: str) -> str:
    """F-06 兜底文案。重生成 2 次仍不合规时调用，绝不裸奔。"""
    fallbacks = {
        "hazard": "识别遇到问题，建议重新拍照",
        "query_data": "查询数据时遇到问题，请尝试缩小查询范围或换个提问方式",
        "query_doc": "知识库暂不可用，请稍后再试",
    }
    return fallbacks.get(agent_type, "处理遇到问题，请稍后再试")


async def run_with_feedback(agent, inputs: dict, query: str, agent_type: str, max_retry: int = 2):
    """带反馈层检查的 Agent 执行循环。

    重生成 ≤ max_retry 次（含首次共 max_retry+1 次），仍不合规转兜底。
    每次打回把"失败原因"作为 retry_hint 注入。
    """
    for _ in range(max_retry + 1):
        output = await agent.run(inputs)
        result = feedback_check(output, query, agent_type)
        if result.passed:
            return output
        inputs["retry_hint"] = result.retry_hint
        # TODO: 埋点 hz_waste_reply（PRD 第十二章）
    return fallback(agent_type)
