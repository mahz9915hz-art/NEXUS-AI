
import os
import httpx


class NexusSearch:

    def __init__(self):
        self.api_key = os.getenv("BRAVE_SEARCH_API_KEY")
        self.endpoint = (
            "https://api.search.brave.com/res/v1/web/search"
        )

    async def search(self, query, count=5):
        if not self.api_key:
            return {
                "error": "Search API key is not configured"
            }

        headers = {
            "Accept": "application/json",
            "X-Subscription-Token": self.api_key
        }

        params = {
            "q": query,
            "count": min(max(count, 1), 10),
            "search_lang": "ar",
            "safesearch": "strict"
        }

        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(
                self.endpoint,
                headers=headers,
                params=params
            )

            response.raise_for_status()
            data = response.json()

        results = []

        for item in data.get("web", {}).get("results", []):
            results.append({
                "title": item.get("title"),
                "url": item.get("url"),
                "description": item.get("description")
            })

        return {"results": results}
