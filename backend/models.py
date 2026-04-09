import uuid
from sqlalchemy import Column, Text, TIMESTAMP, func
from sqlalchemy.dialects.postgresql import UUID, ARRAY
from pgvector.sqlalchemy import Vector
from database import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)
    email = Column(Text, nullable=False)
    profile_link = Column(Text, nullable=False)
    summary = Column(Text, nullable=False)
    tags = Column(ARRAY(Text), nullable=False)
    past_clients = Column(ARRAY(Text), nullable=False)
    embedding = Column(Vector(3072), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now(), nullable=False)
