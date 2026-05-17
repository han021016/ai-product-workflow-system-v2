import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

def web_competitor_research(product_idea: str, competitors: str) -> str:
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return "TAVILY_API_KEY is missing. Please add it to your .env file to enable real web research."

    if not competitors or not competitors.strip():
        return "No competitors provided. Web research skipped."

    client = TavilyClient(api_key=api_key)

    competitor_list = [
        x.strip()
        for x in competitors.replace("，", ",").split(",")
        if x.strip()
    ]

    all_results = []
    for competitor in competitor_list:
        query = f"{competitor} product features pricing target users competitors"
        response = client.search(
            query=query,
            search_depth="advanced",
            max_results=5,
            include_answer=True,
            include_raw_content=False
        )

        all_results.append(f"\n## Competitor: {competitor}\n")
        if response.get("answer"):
            all_results.append(f"Search Answer: {response.get('answer')}\n")

        for idx, item in enumerate(response.get("results", []), 1):
            title = item.get("title", "")
            url = item.get("url", "")
            content = item.get("content", "")
            all_results.append(f"{idx}. {title}\nURL: {url}\nContent: {content}\n")

    return "\n".join(all_results)
