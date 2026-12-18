import requests

from config import (
    TAVILY_API_KEY,
    TAVILY_URL
)


def search_evidence(query):

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": query,
        "search_depth": "advanced",
        "max_results": 5,
        "include_answer": False
    }

    response = requests.post(
        TAVILY_URL,
        json=payload,
        timeout=45
    )

    response.raise_for_status()

    data = response.json()

    evidence = []

    for result in data.get("results", []):

        evidence.append({

            "title": result.get("title", ""),

            "url": result.get("url", ""),

            "content": result.get("content", ""),

            "score": result.get("score", 0)

        })

    return evidence


# =====================================
# SUPPORTING AND CONTRADICTING SEARCH
# =====================================

def search_both_sides(claim):

    supporting_query = (
        f"Evidence and reliable sources supporting "
        f"the following claim: {claim}"
    )

    contradicting_query = (
        f"Evidence, counterarguments and reliable sources "
        f"challenging or contradicting the following claim: {claim}"
    )

    supporting_results = search_evidence(
        supporting_query
    )

    contradicting_results = search_evidence(
        contradicting_query
    )

    combined_results = []

    seen_urls = set()

    # Supporting evidence

    for item in supporting_results:

        url = item.get("url", "")

        if url and url in seen_urls:
            continue

        if url:
            seen_urls.add(url)

        item["evidence_type"] = "SUPPORTING"

        combined_results.append(item)

    # Contradicting evidence

    for item in contradicting_results:

        url = item.get("url", "")

        if url and url in seen_urls:
            continue

        if url:
            seen_urls.add(url)

        item["evidence_type"] = "CONTRADICTING"

        combined_results.append(item)

    return combined_results