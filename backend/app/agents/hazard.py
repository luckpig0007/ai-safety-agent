"""识隐患 Agent。对应 PRD 7.3、constraints.md C-03/C-04。

治"复述/听不懂"的关键：固定 System Prompt（用户不传角色指令）+ 强制结构化 JSON 输出。
"""


class HazardAgent:
    """调多模态视觉模型，按 10 类枚举识别，输出结构化 JSON。"""

    async def run(self, inputs: dict) -> dict:
        """
        TODO Task 6 完整实现：
        - inputs: {image_url, intent?}
        - 输出 {has_hazard, hazards:[{type,location,description,severity}], note}
        - type 必须在 HAZARD_TAXONOMY（C-04）
        """
        raise NotImplementedError("Task 6: PRD 6.2 R-14~R-22")
