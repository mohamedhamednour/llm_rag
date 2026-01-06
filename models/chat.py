from sqlalchemy import Column, String, Float
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
import uuid
from core.database import Base

class Chat(Base):
    __tablename__ = "chats"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, unique=True, index=True)
    user_id = Column(PG_UUID(as_uuid=True), nullable=False, index=True)
    message = Column(String, nullable=False)
    response = Column(String, nullable=False)
    confidence_score = Column(Float, nullable=True)
