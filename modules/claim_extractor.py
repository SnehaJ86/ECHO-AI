import json

from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL


client = Groq(
    api_key=GROQ_API_KEY
)


def call_groq(prompt):

    response = client.chat.completions.create(

        model=GROQ_MODEL,

        messages=[

            {
                "role": "system",
                "content": """
                You are an expert factual claim extraction system.
                Extract independently verifiable factual claims.
                Never invent claims.
                """
            },

            {
                "role": "user",
                "content": prompt
            }

        ],

        temperature=0.1

    )

    return response.choices[0].message.content


def extract_claims(text):

    prompt = f"""

    Extract factual claims from this text.

    Return valid JSON:

    {{
        "claims": [
            {{
                "claim_id": 1,
                "claim": "factual statement"
            }}
        ]
    }}

    Maximum 15 claims.

    TEXT:

    {text[:12000]}

    """

    response = call_groq(prompt)

    try:

        start = response.find("{")
        end = response.rfind("}") + 1

        data = json.loads(
            response[start:end]
        )

        return data.get("claims", [])

    except (json.JSONDecodeError, ValueError):

        raise ValueError(
            "Could not extract claims from Groq response."
        )