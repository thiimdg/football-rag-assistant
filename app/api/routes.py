from fastapi import APIRouter, HTTPException
from app.models import ChatRequest, ChatResponse
from app.rag.chain import RAGChain


router = APIRouter()
rag_chain = RAGChain()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        result = rag_chain.run(request.question)
        
        return ChatResponse(
            answer=result['answer'],
            sources=result['sources']
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    return {"status": "ok"}
