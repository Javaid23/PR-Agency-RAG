import os
import asyncio
from typing import List
from google import genai
from google.genai import types
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not set in environment")

client = genai.Client(api_key=GEMINI_API_KEY)

async def embed_text(text: str, task_type: str = "retrieval_document") -> List[float]:
    def _embed() -> List[float]:
        response = client.models.embed_content(
            model="models/gemini-embedding-001",
            contents=text,
            config=types.EmbedContentConfig(task_type=task_type),
        )
        return [float(x) for x in response.embeddings[0].values]

    return await asyncio.to_thread(_embed)
