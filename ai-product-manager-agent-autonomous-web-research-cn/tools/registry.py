from tools.web_research import web_competitor_research
from tools.metrics import metrics_framework
from tools.generators import (
    summarize_research,
    generate_strategy,
    generate_persona,
    generate_prd,
    generate_roadmap,
    generate_final_report,
)

def run_tool(tool_name: str, state: dict) -> str:
    if tool_name == "competitor_research":
        return web_competitor_research(state.get("product_idea", ""), state.get("competitors", ""))
    if tool_name == "summarize_research":
        return summarize_research(state)
    if tool_name == "metrics_framework":
        return metrics_framework()
    if tool_name == "generate_strategy":
        return generate_strategy(state)
    if tool_name == "generate_persona":
        return generate_persona(state)
    if tool_name == "generate_prd":
        return generate_prd(state)
    if tool_name == "generate_roadmap":
        return generate_roadmap(state)
    if tool_name == "generate_final_report":
        return generate_final_report(state)
    return f"Unknown tool: {tool_name}"

AVAILABLE_TOOLS = [
    "competitor_research",
    "summarize_research",
    "metrics_framework",
    "generate_strategy",
    "generate_persona",
    "generate_prd",
    "generate_roadmap",
    "generate_final_report",
]
