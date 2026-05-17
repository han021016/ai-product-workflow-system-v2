# AI 产品经理 Agent｜Autonomous Web Research 版

这是一个面向产品经理场景的 AI Agent 项目，基于 **DeepSeek API + Tavily 联网搜索 + Streamlit** 构建。

## 核心能力

- 自主规划：Agent 会根据当前状态决定下一步动作
- 联网竞品研究：通过 Tavily 搜索真实网页信息
- 研究总结：将原始搜索结果转化为产品洞察
- 动态工具调用：Planner 自主选择要调用的工具
- Agent 工作区：每一步结果都会写入 Workspace
- Agent 记忆：保存历史产品方向、研究洞察和复盘反馈
- AI 复盘：Reviewer 对最终方案评分
- 历史记录：支持点击历史项目并恢复结果
- 报告导出：支持 Markdown / HTML 下载

## Agent 执行逻辑

```text
观察当前状态 → 规划下一步 → 选择工具 → 执行动作 → 更新工作区 → AI复盘 → 继续或停止
```

## 运行方式

```bash
pip3 install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

## .env 配置

```env
DEEPSEEK_API_KEY=你的 DeepSeek API Key
DEEPSEEK_MODEL=deepseek-v4-flash
DEEPSEEK_BASE_URL=https://api.deepseek.com

TAVILY_API_KEY=你的 Tavily API Key

MAX_AGENT_STEPS=10
```

home page：

<img width="2338" height="1400" alt="6c624a4dd85fd2ae44265be18a58ac0b" src="https://github.com/user-attachments/assets/13427a89-db6a-4c1c-89ca-63c1aa309801" />

