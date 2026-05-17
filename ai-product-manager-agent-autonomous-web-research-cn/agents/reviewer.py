import re
from utils.llm import call_llm

def review_state(state: dict) -> dict:
    system = "You are a strict product quality reviewer."
    user = f"""
Review the current product plan and decide whether it is complete.

Score from 0-100.
First line must be: Score: number

Check:
- Research quality
- Strategy clarity
- Persona quality
- PRD completeness
- Roadmap quality
- Metrics quality
- Risks and edge cases

Workspace:
{state.get('workspace', {})}

Final Report:
{state.get('final_report', '')}
"""
    review = call_llm(system, user, temperature=0.2)
    match = re.search(r"Score\s*[:：]\s*(\d+)", review)
    score = int(match.group(1)) if match else 70
    return {"review": review, "score": score}
