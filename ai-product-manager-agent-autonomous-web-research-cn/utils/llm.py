import os
import requests
from dotenv import load_dotenv

load_dotenv()

def call_llm(system_prompt: str, user_prompt: str, temperature: float = 0.4) -> str:
    api_key = os.getenv("DEEPSEEK_API_KEY")
    model = os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash")
    base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/")

    if not api_key:
        raise ValueError("DEEPSEEK_API_KEY is missing. Please add it to your .env file.")

    url = f"{base_url}/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": temperature
    }

    response = requests.post(url, headers=headers, json=payload, timeout=180)
    if response.status_code != 200:
        raise RuntimeError(f"DeepSeek API error {response.status_code}: {response.text}")

    data = response.json()
    return data["choices"][0]["message"]["content"]
