from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config import settings


class DocumentProcessor:
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=settings.chunk_size,
            chunk_overlap=settings.chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
    
    def process_articles(self, articles):
        # processa os artigos e divide em chunks
        documents = []
        
        for article in articles:
            content = article.get('content', '')
            if not content:
                continue
            
            # divide o conteúdo em chunks menores
            chunks = self.text_splitter.split_text(content)
            
            for i, chunk in enumerate(chunks):
                doc = {
                    'content': chunk,
                    'metadata': {
                        'title': article.get('title', ''),
                        'url': article.get('url', ''),
                        'source': article.get('source', ''),
                        'chunk_index': i,
                        'total_chunks': len(chunks)
                    }
                }
                documents.append(doc)
        
        return documents
    
    def add_custom_documents(self):
        # adiciona alguns documentos fixos sobre futebol brasileiro
        # isso garante que o RAG tenha informações básicas
        
        custom_docs = [
            {
                'content': '''O Campeonato Brasileiro de Futebol, também conhecido como Brasileirão, 
                é a principal competição de futebol do Brasil. Foi criado em 1959 mas o formato 
                atual com pontos corridos começou em 2003. O Flamengo é o maior campeão com 8 títulos.''',
                'metadata': {
                    'title': 'História do Brasileirão',
                    'source': 'knowledge_base',
                    'chunk_index': 0,
                    'total_chunks': 1
                }
            },
            {
                'content': '''A Copa do Brasil é uma competição eliminatória que reúne times de todas 
                as divisões do Brasil. Foi criada em 1989. O Cruzeiro é o maior campeão com 6 títulos, 
                seguido pelo Grêmio com 5.''',
                'metadata': {
                    'title': 'Copa do Brasil',
                    'source': 'knowledge_base',
                    'chunk_index': 0,
                    'total_chunks': 1
                }
            },
            {
                'content': '''O Campeonato Paulista é o estadual mais tradicional do Brasil. 
                Foi criado em 1902. O Corinthians é o maior campeão com 30 títulos, seguido pelo 
                Palmeiras com 25 e São Paulo com 22.''',
                'metadata': {
                    'title': 'Campeonato Paulista',
                    'source': 'knowledge_base',
                    'chunk_index': 0,
                    'total_chunks': 1
                }
            },
            {
                'content': '''O Campeonato Carioca é o estadual do Rio de Janeiro. Foi criado em 1906. 
                O Flamengo é o maior campeão com 37 títulos, seguido pelo Fluminense com 32 e Vasco com 24.''',
                'metadata': {
                    'title': 'Campeonato Carioca',
                    'source': 'knowledge_base',
                    'chunk_index': 0,
                    'total_chunks': 1
                }
            },
            {
                'content': '''A Libertadores é a principal competição de clubes da América do Sul. 
                O Brasil é o país com mais títulos. Palmeiras tem 3 títulos, Flamengo tem 3, 
                São Paulo tem 3, Grêmio tem 3, Santos tem 3, Corinthians tem 2, Internacional tem 2, 
                Vasco tem 1, Cruzeiro tem 2 e Atlético-MG tem 1.''',
                'metadata': {
                    'title': 'Copa Libertadores',
                    'source': 'knowledge_base',
                    'chunk_index': 0,
                    'total_chunks': 1
                }
            }
        ]
        
        return custom_docs
