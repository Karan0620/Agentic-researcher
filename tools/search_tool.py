import os
import requests
from dotenv import load_dotenv

load_dotenv()

SERPER_API_KEY = os.getenv("SERPER_API_KEY")

def web_search(query: str) -> str:
    """Search the web using Serper API"""
    url = "https://google.serper.dev/search"

    payload = {"q": query}
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)
    data = response.json()

    results = []
    for item in data.get("organic", [])[:5]:
        title = item.get("title")
        snippet = item.get("snippet")
        link = item.get("link")
        results.append(f"{title}\n{snippet}\n{link}\n")

    return "\n".join(results)