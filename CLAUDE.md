# AI小浩 — 项目指南

> Codex（或任意 AI 编程 Agent）启动时自动读取本文件。先读这里，再读 `docs/` 和 `.claude/rules/`。

## 产品概述

- **产品名称**：AI小浩
- **形态**：建筑施工安全员 AI 工作台，嵌入宿主平台 D6 首页对话框（文字/语音/图片）
- **核心价值**：把安全员从「人找信息」翻转成「信息找人」——识隐患（拍照自动生成巡检单）、问数据（自然语言查库）、问文档（RAG 查规范）
- **目标用户**：施工现场安全员（持证，懂业务、不懂 SQL、排斥复杂操作）
- **一期范围**：被动响应型三大能力 + Harness 三层（约束/反馈/门控）治「很笨」；主动归因 / 每日简报 / 异常推送留二期
- **架构核心**：Dify Workflow（保留）+ Harness 反馈/门控外壳（自研）+ 安全/可观测（自研）

## 技术栈

- **前端**：React 19 + Ant Design 6 + ProComponents（对话窗口 + 结构化卡片渲染，嵌入 D6）
- **后端**：Python + FastAPI（BFF 网关 + Harness 外壳 + 安全 + 可观测）
- **AI 编排**：Dify 自部署版（Workflow 编排 + LLM 节点）—— 配置层，不在本代码库
- **NL2SQL**：高频模板（12 个）+ Supersonic 兜底（未命中走自由查询）
- **AI 模型**：多模态 LLM API（识隐患）+ Haiku 级轻量 LLM（Router，省成本）+ LLM（问文档 RAG）
- **向量库**：RAG 知识库（问文档，安全规范文档）
- **数据库**：PostgreSQL（平台配置/对话历史）+ MySQL（客户业务库，只读）+ Redis（缓存/SSE 连接）
- **响应**：SSE 流式（打字机效果）
- **部署**：Docker（嵌入 D6，第一期单租户）

> 技术栈为建议值，不确定处由 Codex 在初始化时确认后补全。

## 项目文件索引

- @docs/开发导读.md — ⭐ 开发同事先读这份（10 分钟 onboarding：规范怎么配合 / 怎么开工 / 红线 / 坑）
- @docs/prd/AI小浩_PRD_2026-06-30.md — 完整产品需求文档（业务真理源）
- @docs/TASKS.md — 任务拆解清单（一窗口一任务）
- @.claude/rules/constraints.md — 约束层规则（事前：AI 能做什么/不能做什么）
- @.claude/rules/feedback.md — 反馈层规则（事后：AI 输出怎么检查）
- @.claude/rules/gatekeep.md — 门控层规则（终局：上线前验收标准，给开发宣讲用）

## 核心约束（硬规则）

1. **产品定位边界**：是安全员被动响应工具，不是事故预测/法律责任判定工具，不是主动预警系统（二期才做）
2. **AI 输出约束**：识隐患只能「识别 + 归类 10 类枚举 + 输出 JSON」，**禁止复述输入、禁止反问、禁止寒暄**
3. **安全边界**：SQL 仅 SELECT；强制注入 `tenant_id` + `project_scope`（`WHERE project_id IN 授权范围`）；问文档无来源不输出；识隐患不自创隐患类型
4. **Harness 执行与评估分离**：干活的 Agent 不自检，由独立反馈层/门控层检查；**废回复率 ≤ 2%** 是核心 KPI
5. **数据安全**：数据库密码 AES-256 加密；客户业务库用只读账号；`.env` 不提交
6. **每个功能必须有错误处理 + 可操作兜底文案**（给下一步建议，不裸奔）

## 编码规范

- **API 返回格式**：统一 JSON `{ code: number, message: string, data: any }`；错误码 `1000` 起编号
- **SSE 格式**：`event: message\ndata: {"type":"text","content":"…"}`；结束 `event: done\ndata: {"session_id":"…","token_count":N}`
- **代码注释语言**：中文
- **数据库操作**：ORM（SQLAlchemy）；客户业务库**只读**
- **敏感信息**：环境变量存储，禁止硬编码（`.env` + `.gitignore`）
- **前端单位**：嵌入 Web 用 px，移动端优先响应式布局
- **System Prompt 版本化**：每次改动记原因 + 效果（ Harness 是迭代的，不是一次到位）
- **规则越加越多 → 输出千篇一律时删软偏好，不是加规则**（见 9 步文章第 8 步）

## 项目目录结构

```
ai-xiaohao-agent/
├── CLAUDE.md                  ✅ 本文件
├── .gitignore                 ✅
├── .env.example               ✅ 环境变量模板（复制为 .env）
├── docker-compose.yml         ✅ PostgreSQL + Redis 本地起
├── docs/
│   ├── prd/                   ✅ PRD（业务真理源）
│   └── TASKS.md               ✅ 任务拆解（16 任务）
├── .claude/rules/             ✅ Harness 三层规则（人工写，已就绪）
│   ├── constraints.md         ✅ 约束层（事前，含 C-10 路由演进）
│   ├── feedback.md            ✅ 反馈层（事后）
│   └── gatekeep.md            ✅ 门控层（终局）
├── backend/                   ✅ FastAPI 骨架（/health 可跑），业务逻辑 🔲 待 Codex
│   ├── requirements.txt       ✅
│   ├── README.md              ✅
│   └── app/
│       ├── main.py            ✅ 入口 + /health
│       ├── config.py          ✅ 环境变量配置
│       ├── api/               ✅ 路由占位（chat SSE / admin）
│       ├── harness/           ✅ 三层骨架（feedback 已落代码，校验逻辑 🔲 待填）
│       ├── agents/            ✅ Agent 封装占位（router/hazard/query_data/query_doc/dify_client）
│       ├── security/          ✅ SQL 校验/租户隔离 占位
│       └── observability/     ✅ 日志占位
└── frontend/                  ✅ React+Antd 骨架（对话能跑），卡片渲染 🔲 待 Codex
    ├── package.json / vite.config.ts / tsconfig
    └── src/（main · App · pages/Chat · components/MessageBubble）

图例：✅ 已就绪 ｜ 🔲 待 Codex 按 docs/TASKS.md 实现
```

## 开发节奏

- **一窗口一任务**：每个 Task 开新对话，防上下文溢出导致 AI 变笨
- **大改前 Git 存档**：`git add . && git commit -m "Task N 描述"`
- **实时监控纠偏**：不等全跑完，发现方向不对立刻介入
- **完成验收**：对照 `docs/TASKS.md` 验证标准逐项检查 → `[x]` → Git 存档 → 下一个
