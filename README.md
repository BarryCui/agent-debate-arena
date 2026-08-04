# 🥊 Agent 辩论擂台 (Agent Debate Arena)

输入一个决策议题，正方 / 反方 AI agent 对抗辩论 N 轮，事实核查员核查关键主张，裁判给出带置信度的裁决 + 论点 + 风险清单。
用多 agent 对抗消解单 agent 的"迎合偏差"，辅助真实决策。

![alt text](db52c9b24457af6166a4f1f4e8b297d2.png)
![alt text](8fb36e72f2dd5d2f7d5cc07661bd492c.png)

## 🚀 一键启动（新手推荐）

**前置**：装好这两样（各一个安装包，一路下一步即可）
- [Python 3.10+](https://www.python.org/downloads/)（安装时勾选 **Add to PATH**）
- [Node.js 20+](https://nodejs.org/)

**启动**（任选其一）：
- **Windows**：双击项目根目录的 `start.bat`
- **Mac / Linux / Git Bash**：项目根目录执行 `bash start.sh`

首次启动会自动创建虚拟环境、安装依赖（约 1-2 分钟；之后启动秒开），随后弹出两个窗口运行服务。

**使用**：打开浏览器 👉 **http://localhost:5173**，输入议题（如"我该不该裸辞创业"），点"开辩"。

> 刚启动若打不开，等几秒刷新即可。

**关闭**：关掉弹出的"后端""前端"两个窗口即可（Mac/Linux 按 `Ctrl+C`）。

## 🔑 配置 API Key（必需）

应用需要一个 OpenAI 兼容 LLM 的 API key。二选一：
1. **已用 mmx CLI 登录过**：免配置，自动读 `~/.mmx/config.json`。
2. **没有 mmx**：把 `backend/.env.example` 复制为 `backend/.env`，填入：
   ```
   LLM_API_KEY=你的key
   ```

默认用 MiniMax-M3。换厂商改 `LLM_BASE_URL` / `LLM_MODEL`（见 `.env.example` 注释）。

## ✨ 亮点
- **LangGraph 多智能体编排**：StateGraph + 条件边 + 累加 reducer + 节点级流式
- **事实核查员**：独立核查双方关键主张真伪（属实 / 部分属实 / 不实 / 无法查证）
- **单一 OpenAI 兼容 LLM**：靠 `base_url` 切厂商（MiniMax / OpenAI / DeepSeek / Ollama…）
- **WebSocket 流式**：前端擂台界面实时显示辩论 + 裁决卡

## 🛠 手动启动（进阶）

不想用一键脚本，可分两个终端手动启动：

```bash
# 终端1 - 后端（首次需：python -m venv .venv && .venv/Scripts/pip install -r requirements.txt）
cd backend
./.venv/Scripts/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000

# 终端2 - 前端（首次需：npm install）
cd frontend
npm run dev
```

CLI 单场辩论（不启服务）：`backend/.venv/Scripts/python tests/debate_cli.py "议题" 1`

## 📂 项目结构
```
agent-debate-arena/
  start.bat / start.sh    # 一键启动脚本
  backend/app/
    config.py             # env + mmx config fallback
    llm/client.py         # OpenAI 兼容 ChatOpenAI
    graph/{state,prompts,nodes,graph}.py
    api/debates.py        # REST + WebSocket
    store.py              # 内存辩论记录
    main.py
  backend/tests/{smoke,debate_cli,ws_client}.py
  frontend/src/
    views/ArenaView.vue
    components/{SetupPanel,DebateFeed,MessageBubble,VerdictCard}.vue
    composables/useDebateSocket.ts
```

## 🗺 路线图（留接口）
- token 级流式（打字机效果，当前为节点级）
- 人机协同：观众中途插话质询（LangGraph `interrupt`）
- 多裁判并行投票（`Send` API）
- A2A 跨框架 agent 协作
- 持久化数据库（替换内存 store）
