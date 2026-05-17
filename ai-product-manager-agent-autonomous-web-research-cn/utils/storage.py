import json
import os
from datetime import datetime

DATA_DIR = "data"
HISTORY_FILE = os.path.join(DATA_DIR, "history.json")
MEMORY_FILE = os.path.join(DATA_DIR, "memory.json")

os.makedirs(DATA_DIR, exist_ok=True)

def load_json(path, default):
    if not os.path.exists(path):
        return default
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def load_history():
    return load_json(HISTORY_FILE, [])

def save_history(record):
    history = load_history()
    record["created_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    history.insert(0, record)
    save_json(HISTORY_FILE, history[:50])

def load_memory():
    return load_json(MEMORY_FILE, {
        "product_domains": [],
        "target_users": [],
        "successful_patterns": [],
        "past_feedback": [],
        "research_insights": []
    })

def update_memory(product_idea, target_users, final_report, review, research_summary=""):
    memory = load_memory()
    if product_idea:
        memory["product_domains"] = [product_idea[:80]] + memory.get("product_domains", [])[:9]
    if target_users:
        memory["target_users"] = [target_users] + memory.get("target_users", [])[:9]
    if final_report:
        memory["successful_patterns"] = [final_report[:160]] + memory.get("successful_patterns", [])[:9]
    if review:
        memory["past_feedback"] = [review[:160]] + memory.get("past_feedback", [])[:9]
    if research_summary:
        memory["research_insights"] = [research_summary[:180]] + memory.get("research_insights", [])[:9]
    save_json(MEMORY_FILE, memory)
