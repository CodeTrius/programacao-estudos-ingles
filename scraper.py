import requests
from bs4 import BeautifulSoup

# 1. A URL da página que contém o exercício
url = 'https://exemplo-site-concursos.com/questoes/ingles/123'

# Fazemos o robô acessar a página (finge ser um navegador)
headers = {'User-Agent': 'Mozilla/5.0'} 
resposta = requests.get(url, headers=headers)

# Verificamos se a página carregou corretamente (Status 200 = OK)
if resposta.status_code == 200:
    
    # 2. Transformamos o texto puro em um objeto HTML navegável
    soup = BeautifulSoup(resposta.text, 'html.parser')
    
    # 3. Extraindo o Enunciado
    # Suponha que no "Inspecionar", o enunciado estava numa div com a classe 'enunciado'
    enunciado_html = soup.find('div', class_='enunciado')
    
    if enunciado_html:
        enunciado = enunciado_html.text.strip() # .strip() remove espaços em branco sobrando
        print("ENUNCIADO:")
        print(enunciado)
        print("-" * 30)
    
    # 4. Extraindo as Alternativas
    # Suponha que as alternativas sejam uma lista de elementos com a classe 'alternativa'
    alternativas = soup.find_all('li', class_='alternativa')
    
    print("ALTERNATIVAS:")
    for alt in alternativas:
        print(alt.text.strip())

else:
    print(f"Erro ao acessar a página: {resposta.status_code}")