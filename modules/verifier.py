import json
import re

from modules.claim_extractor import call_groq


def verify_claim(claim, evidence):

    evidence_text = ""

    for index, item in enumerate(
        evidence,
        start=1
    ):

        evidence_text += f"""

        Evidence {index}

        Title: {item['title']}

        URL: {item['url']}

        Content: {item['content']}

        """


    prompt = f"""

    You are an evidence-based claim verification system.

    Your job is to compare a factual claim against the
    provided evidence.

    CLAIM:

    {claim}

    EVIDENCE:

    {evidence_text}

    Determine the verdict.

    Allowed verdicts:

    SUPPORTED
    REFUTED
    MIXED
    INSUFFICIENT

    Rules:

    1. Never invent evidence.
    2. Do not treat absence of evidence as proof of falsehood.
    3. Distinguish between direct and indirect evidence.
    4. Consider contradictory sources.
    5. If evidence is insufficient, use INSUFFICIENT.
    6. Cite evidence numbers in the explanation.
    7. Do not claim that a source proves more than it actually says.

    Return ONLY JSON.

    Format:

    {{
        "verdict": "SUPPORTED",
        "confidence": 0.85,
        "explanation": "Explanation",
        "supporting_evidence": [1],
        "contradicting_evidence": [2]
    }}

    """

    response = call_groq(prompt)

    match = re.search(
        r"\{.*\}",
        response,
        re.DOTALL
    )

    if not match:

        raise ValueError(
            "Invalid verification response"
        )

    result = json.loads(match.group())

    allowed_verdicts = {

        "SUPPORTED",
        "REFUTED",
        "MIXED",
        "INSUFFICIENT"

    }

    verdict = result.get("verdict", "").upper()

    if verdict not in allowed_verdicts:

        raise ValueError(
            "Invalid verdict generated"
        )

    result["verdict"] = verdict

    return result