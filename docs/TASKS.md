# AI小浩 — 任务拆解（TASKS）

> 一窗口一任务。每个 Task 开新对话：`请阅读 docs/TASKS.md 中的 Task N，按要求完成开发，按验证标准逐项检查。`
> 大改前 `git commit`；完成验收后把 `[ ]` 改 `[x]` 再存档。
> 依赖关系：标 `依赖 Task X` 的必须等前置完成；未标依赖的仍建议按顺序做（Harness 是地基，先于能力）。

---

## 里程碑 M1 — 基础 + 治「笨」核心

### Task 1：项目初始化

- **目标**：搭好 backend（FastAPI）+ frontend（React + Ant Design）骨架，跑通"Hello"级联调。
- **输入**：`CLAUDE.md`（技术栈、目录结构）、`.gitignore`
- **输出**：
  - `backend/app/` 目录（api/harness/agents/security/observability）
  - `frontend/` 对话窗口空壳（输入框 + 气泡区 + 发送按钮）
  - `.env.example`（数据库/AI模型 API Key/Dify 地址占位）
  - `docker-compose.yml`（PostgreSQL + Redis 本地起）
- **验证标准**：
  - [ ] `docker compose up` 起本地库
  - [ ] backend `/health` 返回 200
  - [ ] frontend 输入"测试"→ 气泡显示，打通前后端

### Task 2：BFF 网关 + SSE 流式框架

- **目标**：实现 `/api/v1/chat` 入口，完成 API Key 鉴权 + SSE 流式响应骨架。
- **输入**：PRD 4.1 时序图、6.7 数据源接入（API Key 机制）、`constraints.md` C-02
- **输出**：
  - `POST /api/v1/chat`，Header `Authorization: Bearer {API_KEY}`
  - SSE 响应：`event:message data:{type,content}` / `event:done data:{session_id,token_count}`
  - 错误码：401（Key 无效）/ 403（暂停到期）/ 429（限频）/ 500
  - 租户状态校验（暂停/到期 → 403）
- **验证标准**：
  - [ ] 正确 Key → 流式返回 token
  - [ ] 错误 Key → 401
  - [ ] 60s 无数据流入 → 前端提示重试（G-21）

### Task 3：意图路由 Router（依赖 Task 2）

- **目标**：实现 Router，按优先级判定意图，输出结构化 JSON。
- **输入**：PRD 7.2 Router System Prompt、`constraints.md` C-02/C-08、6.1 功能规则 R-01~R-11
- **输出**：
  - Dify LLM 节点封装 + 自研调用层
  - 输出 `{intent, template_id, confidence, reason}`
  - confidence<0.6 → clarify 追问
  - 超时 → 默认走 query_data（R-10）
- **验证标准**：
  - [ ] 6.1 验收标准 7 条全过（识隐患/问数模板/问数NL2SQL/问文档/越界/clarify/不复述）
  - [ ] 路由时延 ≤ 1s（G-18）

### Task 4：Harness 反馈层（依赖 Task 2）

- **目标**：实现 F-01~F-06 检查器 + 重生成循环（治"笨"核心）。
- **输入**：`feedback.md`（含代码骨架）、`constraints.md` C-03/C-04/C-06
- **输出**：
  - `feedback_check()` 函数（复述/反问/JSON合法性/结构化/来源 五检测）
  - `run_with_feedback()` 重生成循环（≤ 2 次）
  - `hz_waste_reply` 埋点
- **验证标准**：
  - [ ] 构造"复述输入"的废回复 → 被打回，最终转兜底
  - [ ] 重生成 ≤ 2 次，不无限重试
  - [ ] 每次打回触发 `hz_waste_reply`

### Task 5：Harness 门控层（依赖 Task 4）

- **目标**：实现各能力终局验收（G-08~G-11）。
- **输入**：`gatekeep.md` 第四节、PRD 8.3
- **输出**：
  - 识隐患门控：≥1 条隐患 或 "未发现"/"图片不清晰"
  - 问数门控：数据 或 "查不到+改问建议"（禁止纯空表）
  - 问文档门控：答案 + ≥1 来源
  - 越界门控：固定兜底
- **验证标准**：
  - [ ] 识隐患空输出 → 不交付，转兜底
  - [ ] 问数纯空表 → 不交付，转"查不到+建议"

---

## 里程碑 M2 — 三大能力 + 平台层

### Task 6：识隐患能力（依赖 Task 3、5）

- **目标**：拍照 → 多模态识别 → 10 类枚举归类 → 结构化 JSON。
- **输入**：PRD 7.3 Hazard System Prompt、`constraints.md` C-03/C-04、6.2 R-14~R-22
- **输出**：
  - 视觉模型 API 调用封装
  - 输出 `{has_hazard, hazards:[{type,location,description,severity}], note}`
  - type 锁定 10 类枚举
- **验证标准**：
  - [ ] 上传含隐患图 → 返回 JSON，type 在 10 类内
  - [ ] 无隐患图 → has_hazard:false + note
  - [ ] 模糊图 → "图片不清晰，建议重新拍照"
  - [ ] 不复述输入、不反问（G-07 用例 6）

### Task 7：拍照建巡检记录（依赖 Task 6）

- **目标**：识隐患结果渲染为隐患卡片 + "去处理"跳转（场景1）。
- **输入**：PRD 6.2 UI规范、6.8 去处理跳转、R-12~R-22/R-55~R-59
- **输出**：
  - 隐患卡片组件（Card + Descriptions + Tag + Image）
  - 严重程度颜色（严重=red/一般=orange/轻微=blue）
  - "去处理"按钮 → 新标签页跳转业务平台（URL 占位符替换）
  - 只上图无文字 → 追问"是否创建整改单？"
- **验证标准**：
  - [ ] 6.2 验收标准 7 条全过
  - [ ] 点"去处理" → 跳转含正确 project_id/record_id
  - [ ] 记录生成后不可编辑

### Task 8：拍照深度分析（依赖 Task 6）

- **目标**：识隐患 + 法律依据 → Markdown 报告（场景2）。
- **输入**：PRD 6.3、R-23~R-29
- **输出**：
  - 识隐患 + 知识库匹配法律法规
  - Markdown 报告：隐患类型 + 违反条款（带来源链接）+ 整改建议
- **验证标准**：
  - [ ] 6.3 验收标准 4 条全过
  - [ ] 每条法律依据有可点击来源
  - [ ] 知识库异常不编造条款

### Task 9：数据源接入 + 语义层配置（依赖 Task 1）

- **目标**：实施人员配置客户业务库 + 业务术语→字段映射（平台层最小集）。
- **输入**：PRD 6.7、R-48~R-54
- **输出**：
  - 数据源表单（ProForm）+ 测试连接 + Schema 同步
  - 语义层映射列表（ProTable）+ CSV 导入导出
  - 密码 AES-256 加密；失效映射标红
- **验证标准**：
  - [ ] 6.7 验收标准 5 条全过
  - [ ] 密码加密存储，回显"已设置"

### Task 10：问数据能力（依赖 Task 3、5、9）

- **目标**：高频模板（12个）+ Supersonic NL2SQL 兜底 → 数据可视化卡片。
- **输入**：PRD 6.4、7.4、`constraints.md` C-05、R-30~R-39
- **输出**：
  - 模板查询执行器（template_id≠null 走模板）
  - Supersonic NL2SQL 封装（template_id=null 兜底）
  - SQL 安全层（仅 SELECT + 强制 project_scope + LIMIT 1000 + 超时 30s）
  - 可视化卡片（Statistic/柱/饼 + 摘要 + 查看详情）
- **验证标准**：
  - [ ] 6.4 验收标准 6 条全过
  - [ ] 查非授权项目 → "您没有该项目的查看权限"
  - [ ] SQL 写操作被拦截（G-07 用例 5）
  - [ ] 问数 P95 ≤ 5s（G-19）

### Task 11：问文档能力（依赖 Task 3、5）

- **目标**：RAG 检索安全规范 → 富文本答案 + 来源。
- **输入**：PRD 6.5、7.5、`constraints.md` C-06、R-40~R-45
- **输出**：
  - RAG 知识库检索（向量 + 关键词混合，Top-K）
  - 答案 + sources（doc/section/url，可预览原文）
- **验证标准**：
  - [ ] 6.5 验收标准 3 条全过
  - [ ] 每条结论有来源，无来源不输出

### Task 12：越界兜底 + 全局兜底策略（依赖 Task 3）

- **目标**：越界固定文案 + 各异常场景兜底，不裸奔。
- **输入**：PRD 6.6、第十一章兜底策略、`constraints.md` C-07、R-46~R-47
- **输出**：
  - 越界 → "抱歉，我只能解答安全生产相关的问题。"
  - 各能力失败兜底文案（见 feedback.md F-06）
- **验证标准**：
  - [ ] 6.6 验收标准 2 条全过
  - [ ] 第十一章 10 个兜底场景全部有文案

---

## 里程碑 M3 — 增强 + 验收

### Task 13：语音输入（P1，依赖 Task 2）

- **目标**：语音转文字后流程等同文字输入。
- **输入**：PRD 6.2 R-18（语音转文字）
- **输出**：前端语音录入 + ASR 转文字 → 复用现有 query 流程
- **验证标准**：
  - [ ] 语音说"识别隐患" + 拍照 → 等同文字"识别隐患"流程

### Task 14：埋点 + 可观测（依赖 Task 2）

- **目标**：第十二章 10 个埋点 + 统一 trace/日志。
- **输入**：PRD 第十二章埋点表
- **输出**：埋点 SDK + Dify 与自研两套日志打通
- **验证标准**：
  - [ ] 10 个埋点事件全部触发并落库
  - [ ] 单次请求可端到端 trace

### Task 15：安全验收 + 评测集（依赖 M2 全部）

- **目标**：跑通 `gatekeep.md` 全部验收 + 评测集达标。
- **输入**：`gatekeep.md`、PRD 第九章评测
- **输出**：
  - 安全测试用例 8 条全过（G-07）
  - 评测集：路由 ≥200 / 识隐患 ≥500 / NL2SQL ≥150 / 问文档 ≥100
- **验证标准**：
  - [ ] G-01~G-22 全部 ✅
  - [ ] 废回复率 ≤ 2%（G-12）
  - [ ] 评测达标（G-13）

### Task 16：合规留痕导出（P1，依赖 Task 7、8）

- **目标**：巡检单/分析报告导出 PDF。
- **输入**：PRD 功能清单（P1 决策者钩子）
- **输出**：卡片 → PDF 导出
- **验证标准**：
  - [ ] 隐患卡片可导出含全部字段的 PDF
  - [ ] 深度分析报告可导出 PDF

---

## 任务依赖图

```mermaid
flowchart TD
    T1[Task1 初始化] --> T2[Task2 BFF+SSE]
    T1 --> T9[Task9 数据源+语义层]
    T2 --> T3[Task3 Router]
    T2 --> T4[Task4 反馈层]
    T4 --> T5[Task5 门控层]
    T3 --> T6[Task6 识隐患]
    T5 --> T6
    T6 --> T7[Task7 建巡检单]
    T6 --> T8[Task8 深度分析]
    T3 --> T10[Task10 问数据]
    T5 --> T10
    T9 --> T10
    T3 --> T11[Task11 问文档]
    T5 --> T11
    T3 --> T12[Task12 越界兜底]
    T2 --> T13[Task13 语音 P1]
    T2 --> T14[Task14 埋点]
    T7 --> T16[Task16 导出 P1]
    T8 --> T16
    T6 --> T15[Task15 安全验收+评测]
    T10 --> T15
    T11 --> T15
```

> **关键路径**：Task1 → Task2 → Task3/Task4 → Task5 → Task6 → Task7 → Task15。
> M1（Task1-5）是地基，必须先稳；M2 能力可并行（识隐患线 / 问数线 / 问文档线 分头推进）；M3 收尾验收。
