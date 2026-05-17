import os
from dotenv import load_dotenv
from agents.planner import plan_next_action
from agents.reviewer import review_state
from tools.registry import run_tool
from utils.storage import load_memory, save_history, update_memory
from utils.export import save_outputs

load_dotenv()

def run_autonomous_agent(product_idea, target_users, platform, competitors):
    max_steps = int(os.getenv("MAX_AGENT_STEPS", "10"))

    state = {
        "product_idea": product_idea,
        "target_users": target_users,
        "platform": platform,
        "competitors": competitors,
        "workspace": {},
        "memory": load_memory(),
        "trace": [],
        "steps_used": 0,
        "max_steps": max_steps,
        "final_report": "",
        "review": "",
        "score": 0,
    }

    while state["steps_used"] < max_steps:
        state["steps_used"] += 1

        action_plan = plan_next_action(state)
        action = action_plan.get("action", "finish")
        save_as = action_plan.get("save_as", action)

        state["trace"].append(
            f"Step {state['steps_used']}: Planner chose action={action}, save_as={save_as}, reason={action_plan.get('reason')}"
        )

        if action == "finish":
            state["trace"].append("Planner decided to finish.")
            break

        output = run_tool(action, state)

        if save_as == "final_report" or action == "generate_final_report":
            state["final_report"] = output
        else:
            state["workspace"][save_as] = output

        state["trace"].append(f"Executed tool: {action}. Output saved as: {save_as}")

        if state.get("final_report"):
            review_result = review_state(state)
            state["review"] = review_result["review"]
            state["score"] = review_result["score"]
            state["trace"].append(f"Reviewer scored current result: {state['score']}")

            if state["score"] >= 85:
                state["trace"].append("Completion criteria met. Agent stops.")
                break
            else:
                state["trace"].append("Completion criteria not met. Agent continues if steps remain.")
                if state["steps_used"] < max_steps:
                    state["final_report"] = ""

    if not state.get("final_report"):
        state["trace"].append("Max steps reached or no final report. Forcing final report generation.")
        state["final_report"] = run_tool("generate_final_report", state)
        review_result = review_state(state)
        state["review"] = review_result["review"]
        state["score"] = review_result["score"]

    md, html, md_path, html_path = save_outputs(state)
    state["_markdown"] = md
    state["_html"] = html
    state["_md_path"] = md_path
    state["_html_path"] = html_path

    update_memory(
        product_idea,
        target_users,
        state.get("final_report", ""),
        state.get("review", ""),
        state.get("workspace", {}).get("research_summary", "")
    )

    save_history({
        "product_idea": product_idea,
        "target_users": target_users,
        "platform": platform,
        "competitors": competitors,
        "score": state.get("score"),
        "steps_used": state.get("steps_used"),
        "final_report": state.get("final_report"),
        "review": state.get("review"),
        "workspace": state.get("workspace"),
        "trace": state.get("trace"),
        "markdown": state.get("_markdown"),
        "html": state.get("_html"),
    })

    return state
