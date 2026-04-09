from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, Field

class ProfileBase(BaseModel):
    name: str
    email: str
    profile_link: str
    summary: str
    tags: List[str]
    past_clients: List[str]

class ProfileCreate(ProfileBase):
    pass

class ProfileUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    profile_link: Optional[str] = None
    summary: Optional[str] = None
    tags: Optional[List[str]] = None
    past_clients: Optional[List[str]] = None

class ProfileOut(ProfileBase):
    id: UUID

    class Config:
        from_attributes = True

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    history: List[ChatMessage] = Field(default_factory=list)

class ProfileMatch(ProfileOut):
    similarity: float
    final_score: float

class ChatResponse(BaseModel):
    reply: str
    profiles: List[ProfileOut]
    status: str
