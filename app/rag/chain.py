from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from app.config import settings
from app.rag.retriever import QdrantRetriever


class RAGChain:
    def __init__(self):
        self.retriever = QdrantRetriever()
        self.llm = ChatOpenAI(
            model=settings.openai_model,
            api_key=settings.openai_api_key,
            temperature=0.7
        )
        
        # template do prompt
        self.prompt_template = ChatPromptTemplate.from_template("""
Você é um assistente especializado em futebol brasileiro. 
Use as informações fornecidas no contexto para responder à pergunta do usuário.
Se não souber a resposta com base no contexto, diga que não tem informações suficientes.

Contexto:
{context}

Pergunta: {question}

Responda de forma natural e objetiva, em português do Brasil.
""")
    
    def _format_context(self, documents):
        # formata os documentos recuperados em um contexto único
        contexts = []
        for i, doc in enumerate(documents, 1):
            content = doc['content']
            source = doc['metadata'].get('source', 'desconhecido')
            contexts.append(f"[{i}] Fonte: {source}\n{content}")
        
        return "\n\n".join(contexts)
    
    def run(self, question):
        # executa o pipeline RAG completo
        
        # 1. recupera documentos relevantes
        documents = self.retriever.search(question)
        
        if not documents:
            return {
                'answer': 'Não encontrei informações relevantes sobre isso no momento.',
                'sources': []
            }
        
        # 2. formata o contexto
        context = self._format_context(documents)
        
        # 3. prepara o prompt
        prompt = self.prompt_template.format(
            context=context,
            question=question
        )
        
        # 4. chama o LLM
        response = self.llm.invoke(prompt)
        answer = response.content
        
        # 5. extrai as fontes
        sources = []
        for doc in documents:
            title = doc['metadata'].get('title', 'Sem título')
            url = doc['metadata'].get('url', '')
            if url:
                sources.append(f"{title} ({url})")
            else:
                sources.append(title)
        
        return {
            'answer': answer,
            'sources': list(set(sources))  # remove duplicados
        }
