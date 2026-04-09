from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_session
from schemas import ChatRequest, ChatResponse
from services.rag import build_chat_response

router = APIRouter(prefix="/api/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
async def chat(payload: ChatRequest, session: AsyncSession = Depends(get_session)):
    try:
        reply, profiles, status = await build_chat_response(
            session=session,
            user_message=payload.message,
            history=[m.model_dump() for m in payload.history],
        )
        # Strip similarity/final_score before returning to UI
        sanitized = [
            {
                "id": p["id"],
                "name": p["name"],
                "email": p["email"],
                "profile_link": p["profile_link"],
                "summary": p["summary"],
                "tags": p["tags"],
                "past_clients": p["past_clients"],
            }
            for p in profiles
        ]
        return {"reply": reply, "profiles": sanitized, "status": status}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
