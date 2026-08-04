# Agent 辩论擂台 - 项目约定

## 是什么
多智能体辩论 Web 应用。LangGraph 编排正方 / 反方对抗 N 轮 -> 事实核查员 -> 裁判裁决。前后端分离。

## 关键约定(改代码前必读)
- **LLM 单一 OpenAI 兼容**：`app/llm/client.py` 的 `get_llm()`，靠 `base_url` 切厂商。**不要**造多 provider 工厂。
- **辩手/核查员节点**：`app/graph/nodes.py`，带角色 system prompt 的单轮 LLM 调用(`_llm_reply`)；无外部工具。
- **辩论图**：`app/graph/graph.py` 的 `build_graph(checkpointer=None)`。流转 `proponent -> opponent -> (route) -> fact_checker -> judge`。`rounds`=正方发言次数，`max_rounds` 控制循环。
- **state transcript**：`Annotated[list, add]` 累加 reducer。节点返回 `{"transcript": [new_msg]}` 即可累加。
- **strip_think**：`nodes.py`，去除 MiniMax-M3 的 `<think>...</think>` 推理标签。
- **WebSocket 事件**：`api/debates.py`，节点级流式(`stream_mode="updates"`)，事件类型 `speaker_start | delta | speaker_end | fact_check | verdict | done | error`。
- **store**：`app/store.py` 内存存 `debate_id -> {state, events}`，MVP 回看用。

## 运行
- **一键启动**：根目录 `start.bat`(Windows) 或 `bash start.sh`(Mac/Linux/Git Bash)，自动建 venv+装依赖+起前后端两窗口。
- 手动后端：`cd backend && ./run.sh`(uvicorn :8000，自动建 venv)
- 前端：`cd frontend && npm run dev`(:5173，proxy `/api` `/ws` 到 :8000)
- CLI：`backend/.venv/Scripts/python tests/debate_cli.py "议题" 1`
- 冒烟：`backend/.venv/Scripts/python tests/smoke.py`

## 环境注意(Windows)
- 控制台输出中文/多语言字符：用 `PYTHONIOENCODING=utf-8` 或 `sys.stdout.reconfigure(encoding="utf-8", errors="replace")`，否则 GBK 崩。
- `npm install --prefix <path>` 在此环境不生效，用 `cd` 子 shell。
- vite dev 默认只监听 IPv6 `[::1]`，浏览器走 IPv4 打不开；`vite.config.ts` 已设 `server.host=true` 监听 0.0.0.0+::1。
- mmx key 在 `~/.mmx/config.json`，`config.py` 自动 fallback 读取。

## 依赖版本(实测)
langgraph 1.2.10 / langchain-openai 1.4.1 / langchain-core 1.5.3 / fastapi 0.141 / Vue 3.5 / Vite 6。

## 路线图(留接口，未实现)
token 级流式 / HITL 观众插话 / 多裁判并行 / 持久化 DB / A2A。
