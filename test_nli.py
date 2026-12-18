from modules.nli_verifier import analyze_evidence


claim = "Electric vehicles produce zero emissions."


evidence = [

    {
        "title": "Electric vehicle emissions",
        "url": "https://example.com/1",
        "content": (
            "Electric vehicles produce no tailpipe "
            "emissions during operation."
        )
    },

    {
        "title": "Battery manufacturing",
        "url": "https://example.com/2",
        "content": (
            "Manufacturing electric vehicle batteries "
            "can generate greenhouse gas emissions."
        )
    },

    {
        "title": "Vehicle popularity",
        "url": "https://example.com/3",
        "content": (
            "Electric vehicle sales are increasing "
            "in several countries."
        )
    }

]


print("\nECHO AI - NLI TEST")

results = analyze_evidence(claim, evidence)


for index, result in enumerate(results, 1):

    print("\n--------------------------")

    print("Evidence:", index)

    print("Title:", result["title"])

    print("NLI Verdict:", result["nli_verdict"])

    print("NLI Score:", result["nli_score"])


print("\nNLI testing completed!")