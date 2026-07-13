"""
Reddit integration for Amoro Lead Finder (READ-ONLY).

This is the exact logic the internal tool uses to talk to the Reddit API:
- OAuth2 client-credentials (a registered `script` app)
- a descriptive User-Agent
- read-only GET /search for a small set of keywords

The app NEVER posts, comments, votes, or messages. There is no write path here.
"""
import httpx

TOKEN_URL = "https://www.reddit.com/api/v1/access_token"
SEARCH_URL = "https://oauth.reddit.com/search"

CLIENT_ID = "<your client id>"
CLIENT_SECRET = "<your client secret>"       # kept in a local .env, never committed
USER_AGENT = "amoro-lead-finder/0.1 by amorodigital"


def get_token() -> str:
    """Obtain an app-only OAuth token (client-credentials grant)."""
    with httpx.Client(timeout=30.0) as client:
        resp = client.post(
            TOKEN_URL,
            data={"grant_type": "client_credentials"},
            auth=(CLIENT_ID, CLIENT_SECRET),
            headers={"User-Agent": USER_AGENT},
        )
        resp.raise_for_status()
        return resp.json()["access_token"]


def search(keyword: str, limit: int = 15) -> list[dict]:
    """Read-only search. Returns public post fields for human review."""
    token = get_token()
    headers = {"Authorization": f"Bearer {token}", "User-Agent": USER_AGENT}
    params = {"q": keyword, "limit": limit, "sort": "new", "type": "link"}

    with httpx.Client(timeout=30.0) as client:
        resp = client.get(SEARCH_URL, headers=headers, params=params)
        resp.raise_for_status()
        children = resp.json().get("data", {}).get("children", [])

    results = []
    for child in children:
        d = child.get("data", {})
        results.append({
            "id": d.get("id"),
            "title": d.get("title", ""),
            "body": d.get("selftext", ""),
            "permalink": "https://www.reddit.com" + d.get("permalink", ""),
            "author": d.get("author"),
            "created_utc": d.get("created_utc"),
        })
    return results


if __name__ == "__main__":
    # Example: a single, manual, low-volume search.
    for post in search("need a website developer", limit=5):
        print(post["title"], "->", post["permalink"])
