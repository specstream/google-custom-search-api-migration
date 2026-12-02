"""Google Custom Search JSON API request, answered by SpecStream. Standard library only.

    SPECSTREAM_API_KEY=... python python/google_cse.py "your query"

The only change from a Google client is the host: https://api.specstream.ai in place of
https://www.googleapis.com. Your SpecStream key goes where Google's key went. cx is accepted and not needed.
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

# Before: "https://www.googleapis.com/customsearch/v1"
ENDPOINT = "https://api.specstream.ai/customsearch/v1"


def custom_search(query: str, num: int = 10, start: int = 1, **params) -> dict:
    """One page of results in Google's shape: items[].title, link, snippet, displayLink."""
    query_string = urllib.parse.urlencode(
        {"key": os.environ["SPECSTREAM_API_KEY"], "q": query, "num": num, "start": start, **params}
    )
    try:
        with urllib.request.urlopen(f"{ENDPOINT}?{query_string}", timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        # Errors come in Google's shape too: {"error": {"code", "message", "status"}}
        raise SystemExit(json.load(error)["error"]["message"]) from None


def search_all(query: str, pages: int = 3, **params):
    """Follow queries.nextPage like a Google client does, up to `pages` pages."""
    start = 1
    for _ in range(pages):
        reply = custom_search(query, start=start, **params)
        yield from reply.get("items", [])
        next_page = reply.get("queries", {}).get("nextPage")
        if not next_page:
            break
        start = next_page[0]["startIndex"]


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "open source vector databases"
    reply = custom_search(query)
    print(f"About {reply['searchInformation']['totalResults']} results\n")
    for i, item in enumerate(reply.get("items", []), 1):
        print(f"{i}. {item['title']}\n   {item['link']}\n   {item.get('snippet', '')}\n")
