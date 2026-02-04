import requests
from bs4 import BeautifulSoup
from datetime import datetime
import time


class FootballScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def scrape_ge_globo(self, max_articles=10):
        # scraping do ge.globo - site mais estável para exemplo
        url = "https://ge.globo.com/futebol/"
        articles = []
        
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # seletores baseados na estrutura atual do site
            news_items = soup.find_all('div', class_='feed-post-body', limit=max_articles)
            
            for item in news_items:
                try:
                    title_elem = item.find('a', class_='feed-post-link')
                    if not title_elem:
                        continue
                    
                    title = title_elem.get_text(strip=True)
                    link = title_elem.get('href', '')
                    
                    # pega o resumo se tiver
                    summary_elem = item.find('div', class_='feed-post-body-resumo')
                    summary = summary_elem.get_text(strip=True) if summary_elem else ""
                    
                    article = {
                        'title': title,
                        'url': link,
                        'summary': summary,
                        'content': f"{title}. {summary}",
                        'source': 'ge.globo',
                        'scraped_at': datetime.now().isoformat()
                    }
                    articles.append(article)
                    
                    # delay pra não sobrecarregar o servidor
                    time.sleep(0.5)
                    
                except Exception as e:
                    print(f"Erro ao processar item: {e}")
                    continue
                    
        except requests.RequestException as e:
            print(f"Erro ao fazer request: {e}")
        
        return articles
    
    def scrape_with_fallback(self):
        # como o scraping pode falhar, vamos ter dados de exemplo
        articles = self.scrape_ge_globo()
        
        if not articles:
            print("Scraping falhou, usando dados de exemplo...")
            articles = self._get_sample_data()
        
        return articles
    
    def _get_sample_data(self):
        # dados de exemplo caso o scraping falhe
        return [
            {
                'title': 'Palmeiras conquista o Brasileirão 2023',
                'url': 'https://example.com/palmeiras',
                'summary': 'Palmeiras foi campeão brasileiro de 2023 com 70 pontos.',
                'content': 'O Palmeiras conquistou o Campeonato Brasileiro de 2023 de forma invicta. O time de Abel Ferreira chegou aos 70 pontos e garantiu o título com duas rodadas de antecedência. O artilheiro do time na competição foi Endrick, com 11 gols.',
                'source': 'sample',
                'scraped_at': datetime.now().isoformat()
            },
            {
                'title': 'Botafogo lidera o Brasileirão 2024',
                'url': 'https://example.com/botafogo',
                'summary': 'Botafogo tem boa campanha no campeonato atual.',
                'content': 'O Botafogo vem fazendo uma excelente campanha no Brasileirão 2024. Com investimentos da SAF, o time alvinegro busca o título nacional após muitos anos. O artilheiro é Tiquinho Soares.',
                'source': 'sample',
                'scraped_at': datetime.now().isoformat()
            },
            {
                'title': 'Flamengo anuncia novo técnico',
                'url': 'https://example.com/flamengo',
                'summary': 'Mudança no comando técnico do rubro-negro.',
                'content': 'O Flamengo anunciou a contratação de um novo treinador para a temporada. A diretoria busca retomar o caminho dos títulos após uma temporada sem grandes conquistas.',
                'source': 'sample',
                'scraped_at': datetime.now().isoformat()
            },
            {
                'title': 'São Paulo vence o Campeonato Paulista',
                'url': 'https://example.com/spfc',
                'summary': 'Título importante para o tricolor paulista.',
                'content': 'O São Paulo conquistou o Campeonato Paulista de 2024. A final foi disputada contra o Palmeiras e o tricolor levou a melhor nos pênaltis após empate em 1 a 1.',
                'source': 'sample',
                'scraped_at': datetime.now().isoformat()
            },
            {
                'title': 'Corinthians enfrenta dificuldades financeiras',
                'url': 'https://example.com/corinthians',
                'summary': 'Clube busca soluções para dívidas.',
                'content': 'O Corinthians tem enfrentado sérios problemas financeiros. A diretoria trabalha em um plano de recuperação e busca investidores para sanar as dívidas do clube.',
                'source': 'sample',
                'scraped_at': datetime.now().isoformat()
            }
        ]
