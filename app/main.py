from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router


app = FastAPI(
    title="Football RAG Assistant",
    description="Assistente de IA especializado em futebol brasileiro usando RAG",
    version="1.0.0"
)

# configura CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# inclui as rotas
app.include_router(router, prefix="")


@app.get("/")
async def root():
    return {
        "message": "Football RAG Assistant API",
        "docs": "/docs"
    }
