"""对话路由：POST /api/v1/chat。

链路：鉴权 → 意图路由 → 能力 Agent → 反馈层 + 门控层 → SSE 流式返回。
对应 PRD 4.1 时序、6.1-6.6 功能、.claude/rules/feedback.md。
"""
from fastapi import APIRouter, Header
from sse_starlette.sse import EventSourceResponse

router = APIRouter()


@router.post("/chat")
async def chat(authorization: str = Header(...)):
    """
    TODO Task 2 完整实现：
    1. 校验 Authorization: Bearer {API_KEY} → 解析 tenant_id（401 无效 / 403 暂停到期）
    2. Router 判定意图（app.agents.router）
    3. 分发能力 Agent：识隐患/问数/问文档/兜底
    4. 反馈层 + 门控层（app.harness）
    5. SSE 流式返回
    """
    # 占位：返回固定 SSE 流，证明前后端链路通
    async def event_generator():
        yield {"event": "message", "data": '{"type":"text","content":"小浩骨架已就绪"}'}
        yield {"event": "done", "data": '{"session_id":"stub","token_count":0}'}

    return EventSourceResponse(event_generator())
