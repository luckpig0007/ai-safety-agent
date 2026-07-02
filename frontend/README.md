# AI小浩 前端（React + Ant Design）

对话窗口 + 结构化卡片渲染，嵌入 D6 宿主。

## 本地启动

```bash
cd ai-safety-agent/frontend
npm install      # 或 pnpm install
npm run dev      # → http://localhost:5173
```

先起后端（见 `backend/README.md`），前端 `/api` 已代理到 `localhost:8000`。
打开 5173，输入消息 → 应看到 AI 回复"小浩骨架已就绪"（后端占位 SSE）。

## 版本说明

- 骨架用 **React 18 + Ant Design 5**（当前稳定，确保能装能跑）
- PRD 规划目标 **React 19 + Ant Design 6 + ProComponents 3**，待 antd 6 稳定后由 Codex 升级
- 卡片渲染（隐患卡片/数据可视化/文档答案）待 Codex 按 `docs/TASKS.md` Task 6/7/10/11 实现

## 目录

```
src/
├── main.tsx                    ← React 入口
├── App.tsx                     ← ConfigProvider（中文 locale）
├── pages/Chat.tsx              ← 对话窗口（SSE 流式联调）
└── components/MessageBubble.tsx← 消息气泡
```
