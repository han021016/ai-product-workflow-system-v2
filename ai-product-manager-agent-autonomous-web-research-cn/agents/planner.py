from utils.llm import call_llm
from utils.json_utils import extract_json
from tools.registry import AVAILABLE_TOOLS

PLANNER_SYSTEM = """You are an autonomous AI Product Manager Agent planner.

You must decide the next best action based on the current state.

Available tools:
- competitor_research
- summarize_research
- metrics_framework
- generate_strategy
- generate_persona
- generate_prd
- generate_roadmap
- generate_final_report

Return ONLY valid JSON:
{
  "thought": "brief reasoning summary",
  "action": "tool name or finish",
  "save_as": "workspace key to save output, or final_report",
  "reason": "why this action is needed"
}

Rules:
- Do not finish until strategy, persona, prd, roadmap, metrics, and final_report exist.
- If competitors are provided and research_raw is missing, use competitor_research and save_as research_raw.
- If research_raw exists but research_summary is missing, use summarize_research and save_as research_summary.
- Use generate_strategy before persona and prd.
- Use generate_persona before generate_prd.
- Use generate_prd before generate_roadmap.
- Use metrics_framework before final_report and save_as metrics.
- Use generate_final_report near the end.
- If final_report exists, choose finish.
"""

def plan_next_action(state: dict) -> dict:
    user = f"""
Current state:
product_idea: {state.get('product_idea')}
target_users: {state.get('target_users')}
platform: {state.get('platform')}
competitors: {state.get('competitors')}
workspace keys: {list(state.get('workspace', {}).keys())}
review: {state.get('review', '')}
steps_used: {state.get('steps_used')}
max_steps: {state.get('max_steps')}
available_tools: {AVAILABLE_TOOLS}
"""
    text = call_llm(PLANNER_SYSTEM, user, temperature=0.2)
    return extract_json(text, {
        "thought": "Fallback plan",
        "action": "generate_strategy",
        "save_as": "strategy",
        "reason": "Need initial strategy"
    })
