import os
from dotenv import load_dotenv

load_dotenv()

# API KEYS
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# GROQ MODEL
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

# API ENDPOINTS
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

TAVILY_URL = "https://api.tavily.com/search"

# VALIDATION
if not GROQ_API_KEY:
    raise ValueError("Groq API key is missing from .env")

if not TAVILY_API_KEY:
    raise ValueError("Tavily API key is missing from .env")