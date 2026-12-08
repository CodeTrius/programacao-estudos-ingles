import argparse
import requests
from bs4 import BeautifulSoup


def main():
    parser = argparse.ArgumentParser(description="Lê enunciados e alternativas de uma página HTML.")
    parser.add_argument("url", help="URL autorizada para consulta")
    args = parser.parse_args()
    try:
        resposta = requests.get(args.url, headers={"User-Agent": "Mozilla/5.0"}, timeout=(5, 20))
        resposta.raise_for_status()
    except requests.RequestException as exc:
        parser.exit(1, f"Falha na consulta HTTP: {type(exc).__name__}\n")
    soup = BeautifulSoup(resposta.text, "html.parser")
    enunciado = soup.find("div", class_="enunciado")
    alternativas = soup.find_all("li", class_="alternativa")
    if not enunciado and not alternativas:
        parser.exit(1, "Nenhum elemento correspondente aos seletores do exemplo.\n")
    if enunciado:
        print("ENUNCIADO:")
        print(enunciado.get_text(strip=True))
        print("-" * 30)
    print("ALTERNATIVAS:")
    for alt in alternativas:
        print(alt.get_text(strip=True))


if __name__ == "__main__":
    main()
