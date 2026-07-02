# AI小浩 后端（FastAPI）

BFF 网关 + Harness 三层外壳（约束/反馈/门控）+ 安全 + 可观测。AI 编排走 Dify（外部）。

## 本地启动

```bash
# 1. 起依赖（PostgreSQL + Redis）
cd ai-safety-agent   # 仓库根目录
docker compose up -d

# 2. 装依赖（建议虚拟环境）
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 3. 配环境变量
cp ../.env.example ../.env   # 按需改

# 4. 跑
uvicorn app.main:app --reload --port 8000

# 5. 验证
curl http://localhost:8000/health   # → {"status":"ok","app":"AI小浩"}
```

## 目录说明

```
app/
├── main.py            ← 入口 + /health + CORS
├── config.py          ← 环境变量配置
├── api/               ← 路由（chat SSE / admin 数据源语义层）
├── harness/           ← ⭐ Harness 三层（治"笨"核心，对应 .claude/rules/）
│   ├── constraints.py ← 约束层（枚举数据等）
│   ├── feedback.py    ← 反馈层（废回复打回，已落代码骨架）
│   └── gatekeep.py    ← 门控层（终局验收）
├── agents/            ← 能力 Agent 封装（调 Dify）：router/hazard/query_data/query_doc
├── security/          ← SQL 安全校验、租户隔离
└── observability/     ← 日志/trace/埋点
```

> 所有 `TODO Task N` 对应 `docs/TASKS.md`，业务逻辑由 Codex 按任务填，本骨架只搭地基 + 占位。
