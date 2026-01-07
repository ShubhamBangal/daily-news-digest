import requests
from config import NEWS_API_KEY, NEWS_API_URL, COUNTRY, CATEGORY, PAGE_SIZE


def get_news():
    """
    Fetch top news and return a list of dictionaries:
    [
        {"title": str, "summary": str, "url": str},
        ...
    ]
    """
    if not NEWS_API_KEY:
        print("⚠ NEWS_API_KEY not set. Please configure environment variables.")
        return []

    try:
        params = {
            "country": COUNTRY,
            "category": CATEGORY,
            "apiKey": NEWS_API_KEY,
            "pageSize": PAGE_SIZE
        }

        response = requests.get(NEWS_API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("status") != "ok" or "articles" not in data:
            return []

        articles = []
        for item in data["articles"]:
            articles.append({
                "title": item.get("title", "No title available"),
                "summary": item.get("description", "No description available."),
                "url": item.get("url", "#")
            })

        return articles

    except requests.exceptions.RequestException as e:
        print(f"⚠ Network/API error: {e}")
        return []

