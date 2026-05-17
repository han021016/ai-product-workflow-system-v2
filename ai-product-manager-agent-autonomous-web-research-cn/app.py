import streamlit as st
from agents.autonomous_agent import run_autonomous_agent
from utils.storage import load_history, load_memory

st.set_page_config(page_title="AI 产品经理 Agent", page_icon="🤖", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
.block-container { padding-top: 2rem; max-width: 1280px; }
.hero {
    padding: 34px 38px; border-radius: 28px;
    background: linear-gradient(135deg, #211827 0%, #4b1d2a 48%, #101827 100%);
    border: 1px solid #314158; box-shadow: 0 20px 60px rgba(0,0,0,0.28); margin-bottom: 22px;
}
.hero h1 { font-size: 44px; margin-bottom: 8px; letter-spacing: -0.5px; }
.hero p { color: #e5e7eb; font-size: 16px; margin-top: 4px; }
.badge {
    display: inline-block; padding: 7px 12px; border-radius: 999px;
    background: rgba(255,75,75,0.24); border: 1px solid rgba(255,100,100,0.35);
    color: #fff; margin-right: 8px; margin-top: 12px; font-size: 13px; font-weight: 600;
}
.feature-card {
    padding: 18px 20px; border-radius: 20px; background: #111820;
    border: 1px solid #263448; min-height: 104px;
}
.feature-card h3 { font-size: 17px; margin: 0 0 8px 0; }
.feature-card p { color: #aeb7c2; margin: 0; font-size: 14px; }
.step-card {
    padding: 14px 16px; border-radius: 14px; background: #0f1720;
    border: 1px solid #243142; margin-bottom: 10px;
}
.small-muted { color: #9ca3af; font-size: 13px; }
.section-title { font-size: 24px; font-weight: 800; margin: 22px 0 12px 0; }
</style>
""", unsafe_allow_html=True)

if "current_result" not in st.session_state:
    st.session_state.current_result = None
if "current_source" not in st.session_state:
    st.session_state.current_source = "new"

def render_result(result: dict):
    if not result:
        return

    st.success(f"已完成 · 质量评分：{result.get('score', '暂无')} · 执行步数：{result.get('steps_used', '暂无')}")
    tabs = st.tabs(["最终方案", "AI 复盘", "Agent 工作区", "执行轨迹", "下载报告"])

    with tabs[0]:
        st.markdown(result.get("final_report", "暂无最终方案。"))

    with tabs[1]:
        st.markdown(result.get("review", "暂无复盘内容。"))

    with tabs[2]:
        workspace = result.get("workspace", {})
        if not workspace:
            st.info("暂无工作区内容。")
        else:
            chinese_names = {
                "research_raw": "联网搜索原始结果",
                "research_summary": "竞品研究总结",
                "strategy": "产品策略",
                "persona": "用户画像",
                "prd": "产品需求文档 PRD",
                "roadmap": "产品路线图",
                "metrics": "指标体系",
            }
            for key, value in workspace.items():
                st.markdown(f"### {chinese_names.get(key, key)}")
                st.markdown(value)
                st.divider()

    with tabs[3]:
        trace = result.get("trace", [])
        if not trace:
            st.info("暂无执行轨迹。")
        else:
            for idx, t in enumerate(trace, 1):
                st.markdown(f"""
                <div class="step-card">
                    <b>步骤 {idx}</b><br>
                    <span class="small-muted">{t}</span>
                </div>
                """, unsafe_allow_html=True)

    with tabs[4]:
        st.download_button("下载 Markdown 报告", data=result.get("_markdown", ""), file_name="ai_product_manager_agent_report.md", mime="text/markdown", use_container_width=True)
        st.download_button("下载 HTML 报告", data=result.get("_html", ""), file_name="ai_product_manager_agent_report.html", mime="text/html", use_container_width=True)

with st.sidebar:
    st.header("产品输入")
    product_idea = st.text_area("产品创意", placeholder="例如：一个帮助大学生自动规划留学申请时间线、文书和材料的 AI Agent。", height=130)
    target_users = st.text_input("目标用户", placeholder="例如：准备申请海外研究生的大学生")
    platform = st.selectbox("平台", ["Web 应用程序", "移动 App", "SaaS 平台", "小程序", "浏览器插件"])
    competitors = st.text_area("竞品 / 参考产品（可选）", placeholder="例如：Notion, ChatGPT, Grammarly, Google Calendar", height=100)
    run_btn = st.button("开始运行 Agent", type="primary", use_container_width=True)

    st.divider()
    st.subheader("历史记录")
    history = load_history()
    if not history:
        st.caption("暂无历史记录。生成后会自动保存。")
    else:
        for idx, item in enumerate(history[:10]):
            title = item.get("product_idea", "未命名项目")
            score = item.get("score", "暂无")
            created = item.get("created_at", "")
            label = f"{title[:16]}...｜评分 {score}" if len(title) > 16 else f"{title}｜评分 {score}"
            if st.button(label, key=f"history_{idx}", use_container_width=True):
                st.session_state.current_result = {
                    "product_idea": item.get("product_idea"),
                    "target_users": item.get("target_users"),
                    "platform": item.get("platform"),
                    "competitors": item.get("competitors"),
                    "score": item.get("score"),
                    "steps_used": item.get("steps_used"),
                    "final_report": item.get("final_report", ""),
                    "trace": item.get("trace", []),
                    "workspace": item.get("workspace", {}),
                    "review": item.get("review", ""),
                    "_markdown": item.get("markdown", ""),
                    "_html": item.get("html", ""),
                }
                st.session_state.current_source = "history"
            st.caption(created)

    st.divider()
    st.subheader("Agent 记忆")
    st.caption("系统会保存历史产品方向、目标用户、研究洞察和复盘反馈。")
    st.json(load_memory(), expanded=False)

st.markdown("""
<div class="hero">
<h1>🤖 AI 产品经理 Agent</h1>
<p>一个具备自主规划、动态工具调用、联网竞品研究、研究总结、记忆和 AI 复盘能力的产品经理智能体。</p>
<span class="badge">自主规划</span>
<span class="badge">联网竞品研究</span>
<span class="badge">动态工具调用</span>
<span class="badge">Agent 记忆</span>
<span class="badge">AI 复盘</span>
</div>
""", unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown('<div class="feature-card"><h3>智能规划</h3><p>Agent 会根据当前状态决定下一步动作，而不是固定流程。</p></div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="feature-card"><h3>联网研究</h3><p>填写竞品后，系统会通过 Tavily 搜索真实网页信息。</p></div>', unsafe_allow_html=True)
with c3:
    st.markdown('<div class="feature-card"><h3>工作区沉淀</h3><p>每一步结果都会写入 Agent 工作区，供后续任务继续使用。</p></div>', unsafe_allow_html=True)
with c4:
    st.markdown('<div class="feature-card"><h3>复盘评分</h3><p>Reviewer 会对最终方案评分，并决定是否需要继续补充。</p></div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">Agent 执行逻辑</div>', unsafe_allow_html=True)
st.markdown("""
```text
观察当前状态 → 规划下一步 → 选择工具 → 执行动作 → 更新工作区 → AI复盘 → 继续或停止
```
""")

if run_btn:
    if not product_idea.strip() or not target_users.strip():
        st.error("请至少填写产品创意和目标用户。")
    else:
        result = None
        with st.status("Agent 正在运行，请稍等...", expanded=True) as status:
            try:
                st.write("1. 读取用户输入和历史记忆")
                st.write("2. Planner 判断下一步动作")
                st.write("3. 如有竞品，优先进行 Tavily 联网搜索")
                st.write("4. 生成研究总结、产品策略、用户画像、PRD、路线图")
                st.write("5. Reviewer 进行质量评分和复盘")
                result = run_autonomous_agent(product_idea, target_users, platform, competitors)
                status.update(label="Agent 运行完成", state="complete")
            except Exception as e:
                status.update(label="运行失败", state="error")
                st.error(f"运行失败：{e}")
        if result:
            st.session_state.current_result = result
            st.session_state.current_source = "new"

if st.session_state.current_result:
    source_text = "历史项目" if st.session_state.current_source == "history" else "本次生成"
    st.markdown(f'<div class="section-title">当前结果 · {source_text}</div>', unsafe_allow_html=True)
    render_result(st.session_state.current_result)
else:
    st.info("在左侧输入产品信息，然后点击“开始运行 Agent”。")

st.markdown('<div class="section-title">推荐测试输入</div>', unsafe_allow_html=True)
st.code("""产品创意：一个帮助大学生自动规划留学申请时间线、文书和材料的 AI Agent。
目标用户：准备申请海外研究生的大学生
平台：Web 应用程序
竞品：Notion, ChatGPT, Grammarly, Google Calendar
""")
