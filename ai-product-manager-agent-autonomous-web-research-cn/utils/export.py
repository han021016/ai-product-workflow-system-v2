import os
from datetime import datetime

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def build_markdown(state: dict) -> str:
    parts = ["# AI Product Manager Autonomous Agent Report\n"]

    parts.append("## User Input\n")
    parts.append(f"- Product Idea: {state.get('product_idea')}\n")
    parts.append(f"- Target Users: {state.get('target_users')}\n")
    parts.append(f"- Platform: {state.get('platform')}\n")
    parts.append(f"- Competitors: {state.get('competitors')}\n")

    parts.append("\n## Final Report\n")
    parts.append(state.get("final_report", ""))

    parts.append("\n## Review\n")
    parts.append(state.get("review", ""))

    parts.append("\n## Execution Trace\n")
    for step in state.get("trace", []):
        parts.append(f"- {step}")

    parts.append("\n## Workspace\n")
    for k, v in state.get("workspace", {}).items():
        parts.append(f"### {k}\n{v}\n")

    return "\n".join(parts)

def build_html(markdown_text: str) -> str:
    safe = markdown_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    safe = safe.replace("\n", "<br>")
    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Autonomous Agent Report</title>
<style>
body {{ font-family: Arial, sans-serif; max-width: 980px; margin: 40px auto; line-height: 1.7; color: #222; }}
h1, h2, h3 {{ color: #111; }}
</style>
</head>
<body>{safe}</body>
</html>"""

def save_outputs(state: dict):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    md = build_markdown(state)
    html = build_html(md)
    md_path = os.path.join(OUTPUT_DIR, f"web_research_agent_report_{ts}.md")
    html_path = os.path.join(OUTPUT_DIR, f"web_research_agent_report_{ts}.html")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    return md, html, md_path, html_path
