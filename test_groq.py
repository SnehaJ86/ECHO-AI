from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL

client = Groq(api_key=GROQ_API_KEY)

response = client.chat.completions.create(
    model=GROQ_MODEL,
    messages=[
        {
            "role": "user",
            "content": "Explain artificial intelligence in two sentences."
        }
    ],
    temperature=0.2
)

print(response.choices[0].message.content)