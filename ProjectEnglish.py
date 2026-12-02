import csv
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from filelock import FileLock


CAMPOS = ["Nivel_CEFR", "Dificuldade", "Tema", "Enunciado", "Opcoes", "Gabarito", "Explicacao"]
CABECALHO = ["ID_Questao", *CAMPOS]


def salvar_lote(caminho, questoes):
    if not isinstance(questoes, list) or not questoes:
        raise ValueError("O lote precisa conter uma lista de questões.")
    linhas = []
    for questao in questoes:
        if not isinstance(questao, dict) or any(campo not in questao for campo in CAMPOS):
            raise ValueError("Questão com campos ausentes.")
        linhas.append([questao[campo] for campo in CAMPOS])

    caminho = Path(caminho)
    with FileLock(str(caminho) + ".lock"):
        temporario = None
        try:
            with NamedTemporaryFile(mode="w", encoding="utf-8", newline="",
                                    dir=caminho.parent, delete=False) as destino:
                temporario = Path(destino.name)
                writer = csv.writer(destino, delimiter=";")
                writer.writerow(CABECALHO)
                ultimo_id = 0
                if caminho.exists() and caminho.stat().st_size:
                    with caminho.open(encoding="utf-8-sig", newline="") as origem:
                        leitor = csv.reader(origem, delimiter=";")
                        if next(leitor, None) != CABECALHO:
                            raise ValueError("Cabeçalho incompatível no CSV existente.")
                        for linha in leitor:
                            if not linha:
                                continue
                            if len(linha) != len(CABECALHO):
                                raise ValueError(f"Registro inválido na linha {leitor.line_num}.")
                            ultimo_id = max(ultimo_id, int(linha[0]))
                            writer.writerow(linha)
                for novo_id, linha in enumerate(linhas, start=ultimo_id + 1):
                    writer.writerow([novo_id, *linha])
            os.replace(temporario, caminho)
        finally:
            if temporario is not None:
                temporario.unlink(missing_ok=True)


def main():
    import google.generativeai as genai

    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
    model = genai.GenerativeModel("gemini-2.5-flash")
    nivel, dificuldade = "A1", "Fácil"
    prompt = f"""Gere 5 questões de inglês para o nível {nivel}, dificuldade {dificuldade}, sobre o tema 'Verb to be'.
        Retorne APENAS um array JSON válido, sem formatação markdown. 
        Cada objeto deve ter exatamente as chaves: "Nivel_CEFR", "Dificuldade", "Tema", "Enunciado", "Opcoes", "Gabarito", "Explicacao"."""
    resposta = model.generate_content(prompt)
    texto = resposta.text.strip().removeprefix("```json").removesuffix("```")
    salvar_lote("exercicios_ingles.csv", json.loads(texto))
    print("Lote salvo com sucesso!")


if __name__ == "__main__":
    main()
