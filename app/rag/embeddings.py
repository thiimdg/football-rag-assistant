from langchain_community.embeddings import HuggingFaceEmbeddings
from app.config import settings


class EmbeddingGenerator:
    def __init__(self):
        # usa um modelo leve e eficiente para embeddings
        self.model = HuggingFaceEmbeddings(
            model_name=settings.embedding_model,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )
    
    def generate(self, texts):
        # gera embeddings para uma lista de textos
        if isinstance(texts, str):
            texts = [texts]
        
        embeddings = self.model.embed_documents(texts)
        return embeddings
    
    def generate_query_embedding(self, query):
        # gera embedding para uma query de busca
        return self.model.embed_query(query)
