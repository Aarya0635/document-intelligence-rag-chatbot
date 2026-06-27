from fastapi import APIRouter
from app.schemas.chat import ChatRequest, ChatResponse, RetrievedChunk
from app.services.retriever_service import retrieve_relevant_chunks

router = APIRouter()


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):

    retrieved = retrieve_relevant_chunks(
        request.question,
        request.top_k
    )

    response_chunks = []

    for chunk in retrieved:
        response_chunks.append(
            RetrievedChunk(
                page=chunk["page"],
                source=chunk["source"],
                text=chunk["text"]
            )
        )

    return ChatResponse(
        question=request.question,
        retrieved_chunks=response_chunks
    )