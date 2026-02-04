import sys
import os

# adiciona o diretório raiz ao path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.scraper import FootballScraper
from app.services.document_processor import DocumentProcessor
from app.rag.retriever import QdrantRetriever


def main():
    print("Iniciando ingestão de dados...")
    
    # inicializa os componentes
    scraper = FootballScraper()
    processor = DocumentProcessor()
    retriever = QdrantRetriever()
    
    # coleta dados
    print("Coletando notícias...")
    articles = scraper.scrape_with_fallback()
    print(f"Coletadas {len(articles)} notícias")
    
    # processa os artigos
    print("Processando documentos...")
    documents = processor.process_articles(articles)
    
    # adiciona documentos customizados (conhecimento base)
    custom_docs = processor.add_custom_documents()
    documents.extend(custom_docs)
    
    print(f"Total de chunks gerados: {len(documents)}")
    
    # limpa a coleção antes de adicionar novos dados
    print("Limpando coleção antiga...")
    retriever.clear_collection()
    
    # adiciona ao Qdrant
    print("Adicionando documentos ao Qdrant...")
    retriever.add_documents(documents)
    
    print("Ingestão concluída!")


if __name__ == "__main__":
    main()
