from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from app.config import settings
from app.rag.embeddings import EmbeddingGenerator
import uuid


class QdrantRetriever:
    def __init__(self):
        self.client = QdrantClient(url=settings.qdrant_url)
        self.collection_name = settings.qdrant_collection_name
        self.embedding_gen = EmbeddingGenerator()
        self.vector_size = 384  # tamanho do vetor do all-MiniLM-L6-v2
        
        # cria a coleção se não existir
        self._ensure_collection()
    
    def _ensure_collection(self):
        # verifica se a coleção existe, se não cria
        collections = self.client.get_collections().collections
        collection_names = [c.name for c in collections]
        
        if self.collection_name not in collection_names:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=self.vector_size,
                    distance=Distance.COSINE
                )
            )
            print(f"Coleção {self.collection_name} criada")
    
    def add_documents(self, documents):
        # adiciona documentos ao qdrant
        if not documents:
            print("Nenhum documento para adicionar")
            return
        
        # gera embeddings para todos os documentos
        texts = [doc['content'] for doc in documents]
        embeddings = self.embedding_gen.generate(texts)
        
        # prepara os pontos para inserção
        points = []
        for i, (doc, embedding) in enumerate(zip(documents, embeddings)):
            point = PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={
                    'content': doc['content'],
                    'metadata': doc.get('metadata', {})
                }
            )
            points.append(point)
        
        # insere em batch
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )
        
        print(f"{len(points)} documentos adicionados ao Qdrant")
    
    def search(self, query, top_k=None):
        # busca documentos relevantes para a query
        if top_k is None:
            top_k = settings.top_k_results
        
        # gera embedding da query
        query_embedding = self.embedding_gen.generate_query_embedding(query)
        
        # faz a busca
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=top_k
        )
        
        # formata os resultados
        documents = []
        for result in results:
            doc = {
                'content': result.payload['content'],
                'metadata': result.payload['metadata'],
                'score': result.score
            }
            documents.append(doc)
        
        return documents
    
    def clear_collection(self):
        # limpa todos os documentos da coleção
        self.client.delete_collection(self.collection_name)
        self._ensure_collection()
        print("Coleção limpa")
