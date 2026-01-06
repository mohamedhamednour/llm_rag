from pydantic import BaseModel
from uuid import UUID
from typing import Optional

class ChatCreate(BaseModel):
    user_id: UUID
    message: str

class ChatResponse(BaseModel):
    id: UUID
    user_id: UUID
    message: str
    response: str
    confidence_score: Optional[float] = None

    class Config:
        orm_mode = True  # مهم لتحويل SQLAlchemy model → Pydantic schema
