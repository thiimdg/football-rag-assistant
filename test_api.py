import requests
import json


def test_chat():
    url = "http://localhost:8000/chat"
    
    questions = [
        "Quem foi campeão do Brasileirão 2023?",
        "Qual time tem mais títulos do Campeonato Paulista?",
        "Quem é o maior campeão da Libertadores no Brasil?",
        "Me fala sobre o Palmeiras",
        "Quantos títulos o Flamengo tem no Carioca?"
    ]
    
    for question in questions:
        print(f"\nPergunta: {question}")
        print("-" * 50)
        
        try:
            response = requests.post(
                url,
                json={"question": question},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"Resposta: {data['answer']}")
                print(f"Fontes: {', '.join(data['sources'])}")
            else:
                print(f"Erro: {response.status_code}")
                print(response.text)
                
        except Exception as e:
            print(f"Erro na requisição: {e}")


if __name__ == "__main__":
    test_chat()
