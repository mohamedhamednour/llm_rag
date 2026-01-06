from pydantic import BaseModel
from typing import List
from langchain_core.messages import HumanMessage
from fastapi import APIRouter
from langchain_ollama import ChatOllama
import sys

class ChatRequest(BaseModel):
    message: str
    thread_id: str = None 

class ChatResponse(BaseModel):
    messages: List[str]

router = APIRouter(prefix="/items", tags=["Items"])

@router.get("/")
async def read_items():
    return [{"item_id": "Foo"}, {"item_id": "Bar"}]
