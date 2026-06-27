from pydantic import BaseModel
from typing import List


class ChatRequest(BaseModel):
    question: str
    top_k: int = 4


class RetrievedChunk(BaseModel):
    page: int
    source: str
    text: str


class ChatResponse(BaseModel):
    question: str
    retrieved_chunks: List[RetrievedChunk]