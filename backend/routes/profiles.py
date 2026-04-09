from typing import List
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_session
from models import Profile
from schemas import ProfileCreate, ProfileUpdate, ProfileOut
from services.embedding import embed_text

router = APIRouter(prefix="/api/profiles", tags=["profiles"])

@router.get("", response_model=List[ProfileOut])
async def list_profiles(session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Profile))
    return result.scalars().all()

@router.post("", response_model=ProfileOut)
async def create_profile(payload: ProfileCreate, session: AsyncSession = Depends(get_session)):
    combined = f"{payload.name}. {payload.summary}. Tags: {', '.join(payload.tags)}. Past clients: {', '.join(payload.past_clients)}"
    embedding = await embed_text(combined)
    profile = Profile(**payload.model_dump(), embedding=embedding)
    session.add(profile)
    await session.commit()
    await session.refresh(profile)
    return profile

@router.put("/{profile_id}", response_model=ProfileOut)
async def update_profile(profile_id: UUID, payload: ProfileUpdate, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Profile).where(Profile.id == profile_id))
    profile = result.scalar_one_or_none()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(profile, key, value)

    combined = f"{profile.name}. {profile.summary}. Tags: {', '.join(profile.tags)}. Past clients: {', '.join(profile.past_clients)}"
    profile.embedding = await embed_text(combined)

    await session.commit()
    await session.refresh(profile)
    return profile

@router.delete("/{profile_id}")
async def delete_profile(profile_id: UUID, session: AsyncSession = Depends(get_session)):
    result = await session.execute(select(Profile).where(Profile.id == profile_id))
    profile = result.scalar_one_or_none()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    await session.delete(profile)
    await session.commit()
    return {"status": "deleted"}
