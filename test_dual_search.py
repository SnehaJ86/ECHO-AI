from modules.evidence_search import search_both_sides


claim = (
    "Electric vehicles are completely environmentally friendly"
)

print("\nTesting dual evidence retrieval...\n")

results = search_both_sides(claim)

print("Total evidence retrieved:", len(results))

for index, item in enumerate(results, 1):

    print("\n--------------------------------")

    print("Evidence:", index)

    print("Type:", item["evidence_type"])

    print("Title:", item["title"])

    print("URL:", item["url"])

    print("Content:", item["content"][:300])

print("\nDual search test completed!")