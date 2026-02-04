# Football RAG Assistant

Um assistente de IA especializado em futebol brasileiro usando RAG (Retrieval-Augmented Generation).

## O que faz

Este projeto é um chatbot que responde perguntas sobre futebol brasileiro usando dados de notícias recentes. Ele usa:

- **RAG** para buscar informações relevantes antes de responder
- **Qdrant** como banco de dados vetorial
- **LangChain** para orquestrar o pipeline
- **FastAPI** para expor a API
- **OpenAI** (ou outro LLM compatível) para gerar respostas

## Como funciona

1. Coleta notícias de sites de futebol
2. Processa e divide em chunks
3. Gera embeddings e armazena no Qdrant
4. Quando o usuário pergunta algo, busca os documentos mais relevantes
5. Usa esses documentos como contexto para o LLM responder

## Estrutura

```
football-rag-assistant/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── config.py            # Configurações
│   ├── models.py            # Pydantic models
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── embeddings.py    # Geração de embeddings
│   │   ├── retriever.py     # Busca no vector DB
│   │   └── chain.py         # Pipeline RAG
│   ├── services/
│   │   ├── __init__.py
│   │   ├── scraper.py       # Web scraping
│   │   └── document_processor.py
│   └── api/
│       ├── __init__.py
│       └── routes.py        # Endpoints
├── data/                    # Dados brutos (gitignored)
├── scripts/
│   └── ingest_data.py       # Script para popular o DB
├── requirements.txt
└── README.md
```

## Setup

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Configure as variáveis de ambiente no arquivo `.env`:
```
OPENAI_API_KEY=sua_chave_aqui
QDRANT_URL=http://localhost:6333
```

3. Suba o Qdrant com Docker:
```bash
docker run -p 6333:6333 -v qdrant_storage:/qdrant/storage qdrant/qdrant
```

4. Ingestão de dados:
```bash
python scripts/ingest_data.py
```

5. Rode a API:
```bash
uvicorn app.main:app --reload
```

## Uso

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "Quem foi o artilheiro do Brasileirão 2023?"}'
```

## Skills demonstradas

- RAG (Retrieval-Augmented Generation)
- Vector databases (Qdrant)
- Embeddings
- LangChain
- FastAPI
- Web scraping
- Processamento de documentos
- Integração com LLMs
