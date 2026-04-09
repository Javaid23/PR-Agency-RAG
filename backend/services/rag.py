import os
import asyncio
from typing import List, Dict, Any, Tuple
from google import genai
from google.genai import types
from dotenv import load_dotenv, find_dotenv
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import Profile
from services.embedding import embed_text
from services.intent import extract_intent

load_dotenv(find_dotenv())

SIMILARITY_THRESHOLD = 0.40
FINAL_SCORE_THRESHOLD = 0.45
MAX_RESULTS = 3
MIN_QUERY_WORDS = 3
GREETINGS = {
    "hi",
    "hello",
    "hey",
    "hi there",
    "hello there",
    "hey there",
    "good morning",
    "good afternoon",
    "good evening",
}
GREETING_PREFIXES = ("hi", "hello", "hey")

SYSTEM_PROMPT = """
You are a helpful PR agency assistant. A client is looking for media or influencer profiles that match their needs.

Start with one friendly sentence like: "Here are the best matches for your campaign." Then present the profiles.

{formatted_profiles}

Each profile entry includes: Name, Email, Profile Link, Summary, Tags, Past Clients, and a Similarity Score.

Your instructions:
1. Greet the client warmly if this is the start of the conversation.
2. Present each matching profile clearly with:
    - Their name and profile link
    - A short "Why this matches" explanation (1 sentence)
    - Notable Experience (max 2)
    - Their tags as areas of expertise
3. Rank them from best to worst match — label the top result clearly as the best match.
4. If the client asks follow-up questions about a specific profile, use only the data provided above to answer.
5. If no profiles were retrieved, say clearly: "I couldn't find a strong match for that query. Could you describe what you're looking for in more detail? For example, the niche, city, or type of media coverage you need."
6. NEVER fabricate names, emails, links, summaries, or any profile data not in the list above.
7. If information about something is not in the provided profiles, say "I don't have that information."
8. Keep responses professional, clear, and conversational.
9. Output plain text only. Do not use Markdown, bullet symbols, headings, or special characters like ** or ##.
10. Return only relevant profiles. Do not pad the list.
11. Keep the reply under 120 words total when possible.
"""

async def retrieve_candidates(session: AsyncSession, query_embedding: List[float]) -> List[Dict[str, Any]]:
    distance = Profile.embedding.cosine_distance(query_embedding)
    stmt = (
        select(Profile, (1 - distance).label("similarity"))
        .order_by(distance)
        .limit(10)
    )
    result = await session.execute(stmt)
    rows = result.all()
    candidates: List[Dict[str, Any]] = []
    for profile, similarity in rows:
        candidates.append(
            {
                "id": profile.id,
                "name": profile.name,
                "email": profile.email,
                "profile_link": profile.profile_link,
                "summary": profile.summary,
                "tags": profile.tags,
                "past_clients": profile.past_clients,
                "similarity": float(similarity),
            }
        )
    return candidates

def rerank(profiles: List[Dict[str, Any]], intent: Dict[str, Any]) -> List[Dict[str, Any]]:
    for p in profiles:
        boost = 0.0
        profile_tags = [t.lower() for t in p["tags"]]
        if intent.get("domain") and intent["domain"].lower() in profile_tags:
            boost += 0.15
        if intent.get("location") and intent["location"].lower() in profile_tags:
            boost += 0.10
        if intent.get("role") and intent["role"].lower() in profile_tags:
            boost += 0.10
        p["final_score"] = float(p["similarity"]) + boost
    return sorted(profiles, key=lambda x: x["final_score"], reverse=True)[:5]

def filter_by_intent(profiles: List[Dict[str, Any]], intent: Dict[str, Any]) -> List[Dict[str, Any]]:
    domain = (intent.get("domain") or "").strip().lower()
    role = (intent.get("role") or "").strip().lower()
    location = (intent.get("location") or "").strip().lower()

    if not any([domain, role, location]):
        return profiles

    filtered: List[Dict[str, Any]] = []
    for profile in profiles:
        tags = [t.lower() for t in profile["tags"]]
        matches = 0
        if domain and domain in tags:
            matches += 1
        if role and role in tags:
            matches += 1
        if location and location in tags:
            matches += 1
        if matches == 0:
            continue
        filtered.append(profile)
    return filtered

def format_profiles(profiles: List[Dict[str, Any]]) -> str:
    lines = []
    for idx, p in enumerate(profiles, start=1):
        lines.append(
            "\n".join(
                [
                    f"Profile {idx}:",
                    f"Name: {p['name']}",
                    f"Email: {p['email']}",
                    f"Profile Link: {p['profile_link']}",
                    f"Summary: {p['summary']}",
                    f"Tags: {', '.join(p['tags'])}",
                    f"Past Clients: {', '.join(p['past_clients'])}",
                    f"Similarity Score: {float(p['similarity']):.2f}",
                    "---",
                ]
            )
        )
    return "\n".join(lines)

def _format_history(history: List[Dict[str, str]]) -> str:
    lines = []
    for item in history:
        role = item.get("role", "user")
        content = item.get("content", "")
        label = "User" if role == "user" else "Assistant"
        lines.append(f"{label}: {content}")
    return "\n".join(lines)

async def build_chat_response(
    session: AsyncSession, user_message: str, history: List[Dict[str, str]]
) -> Tuple[str, List[Dict[str, Any]], str]:
    normalized = " ".join(user_message.strip().lower().split())
    if normalized in GREETINGS or normalized.startswith(GREETING_PREFIXES):
        return (
            "Hi! How can I help with your campaign today?",
            [],
            "no_match",
        )

    intent = await extract_intent(user_message)
    has_intent = any(
        [
            bool(intent.get("domain")),
            bool(intent.get("role")),
            bool(intent.get("location")),
            bool(intent.get("keywords")),
        ]
    )
    if not has_intent and len(normalized.split()) < MIN_QUERY_WORDS:
        return (
            "Could you share a bit more detail? Please mention the niche, city, and type of profile (journalist/influencer).",
            [],
            "no_match",
        )

    query_embedding = await embed_text(user_message, task_type="retrieval_query")
    raw_candidates = await retrieve_candidates(session, query_embedding)
    candidates = [p for p in raw_candidates if float(p["similarity"]) >= SIMILARITY_THRESHOLD]

    if not candidates:
        return (
            "I couldn't find a strong match for that query. Could you describe what you're looking for in more detail? For example, the niche, city, or type of media coverage you need.",
            [],
            "no_match",
        )

    top_profiles = rerank(candidates, intent)
    top_profiles = filter_by_intent(top_profiles, intent)
    top_profiles = [p for p in top_profiles if float(p["final_score"]) >= FINAL_SCORE_THRESHOLD]
    top_profiles = top_profiles[:MAX_RESULTS]

    if not top_profiles:
        return (
            "I couldn't find a strong match for that query. Could you describe what you're looking for in more detail? For example, the niche, city, or type of media coverage you need.",
            [],
            "no_match",
        )
    formatted_profiles = format_profiles(top_profiles)

    system_prompt = SYSTEM_PROMPT.format(formatted_profiles=formatted_profiles)
    history_text = _format_history(history)
    prompt = (
        f"System instructions:\n{system_prompt}\n\n"
        f"Conversation so far:\n{history_text}\n\n"
        f"User: {user_message}\n"
        "Assistant:"
    )

    def _generate() -> str:
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        response = client.models.generate_content(
            model="models/gemini-flash-latest",
            contents=prompt,
            config=types.GenerateContentConfig(temperature=0.3),
        )
        return response.text or ""

    reply = await asyncio.to_thread(_generate)
    return reply, top_profiles, "ok"
