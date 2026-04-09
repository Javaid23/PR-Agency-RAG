import os
import json
import asyncio
from typing import Dict, Any
from google import genai
from google.genai import types
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not set in environment")

client = genai.Client(api_key=GEMINI_API_KEY)

INTENT_PROMPT = """
Extract structured intent from this PR agency query.
Return ONLY a JSON object with these fields:
{
  "domain": "main niche e.g. sports, tech, fashion or null",
  "role": "journalist, influencer, blogger etc or null",
  "location": "city/country or null",
  "keywords": ["list", "of", "key", "terms"]
}
"""

async def extract_intent(message: str) -> Dict[str, Any]:
    def _generate() -> str:
        prompt = f"{INTENT_PROMPT}\nUser message: {message}\nReturn only JSON."
        response = client.models.generate_content(
            model="models/gemini-flash-latest",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0,
                response_mime_type="application/json",
            ),
        )
        return response.text or ""

    content = await asyncio.to_thread(_generate)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"domain": None, "role": None, "location": None, "keywords": []}
