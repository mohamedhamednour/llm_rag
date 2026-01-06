
from pydantic import BaseModel
from uuid import UUID
from typing import Optional
from typing import Optional, List


class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float


class ProductResponse(BaseModel):
    id: UUID
    name: str
    description: Optional[str] = None
    price: float
    embedding: Optional[List[float]] = None  
    search_vector: Optional[List[float]] = None 


    class Config:
        orm_mode = True  


class LLMQuestion(BaseModel):
    question: str
    name_contains: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    limit: Optional[int] = 10