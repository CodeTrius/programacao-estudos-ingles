import os
import google.generativeai as genai
import csv
import json
import time

# 1. Configuração da API
# Substitua pela sua chave gratuita do Google AI Studio
genai.configure(api_key=os.environ["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-2.5-flash')

# 2. Configuração do arquivo CSV
arquivo_csv = "exercicios_ingles.csv"
cabecalhos = ["ID_Questao", "Nivel_CEFR", "Dificuldade", "Tema", "Enunciado", "Opcoes", "Gabarito", "Explicacao"]

# Cria o arquivo e escreve o cabeçalho (executa apenas uma vez)
with open(arquivo_csv, mode='w', newline='', encoding='utf-8') as f:
    # Usando ponto e vírgula para abrir perfeitamente no Excel no Windows
    writer = csv.writer(f, delimiter=';')
    writer.writerow(cabecalhos)

# 3. Estruturação do Loop Inicial (Exemplo com 1 lote pequeno)
id_atual = 1
niveis = ['A1']
dificuldades = ['Fácil']

for nivel in niveis:
    for dificuldade in dificuldades:
        # 4. Montagem do Prompt pedindo formato estruturado
        prompt = f"""
        Gere 5 questões de inglês para o nível {nivel}, dificuldade {dificuldade}, sobre o tema 'Verb to be'.
        Retorne APENAS um array JSON válido, sem formatação markdown. 
        Cada objeto deve ter exatamente as chaves: "Nivel_CEFR", "Dificuldade", "Tema", "Enunciado", "Opcoes", "Gabarito", "Explicacao".
        """

        try:
            # Faz a requisição para a IA
            print(f"Gerando lote {nivel} - {dificuldade}...")
            resposta = model.generate_content(prompt)
            
            # Limpa o texto e converte para dicionário Python
            texto_limpo = resposta.text.strip().removeprefix('```json').removesuffix('```')
            questoes = json.loads(texto_limpo)

            # 5. Gravação segura no arquivo CSV
            with open(arquivo_csv, mode='a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f, delimiter=';')
                for q in questoes:
                    writer.writerow([id_atual, q['Nivel_CEFR'], q['Dificuldade'], q['Tema'], q['Enunciado'], q['Opcoes'], q['Gabarito'], q['Explicacao']])
                    id_atual += 1

            print(f"Lote salvo com sucesso!")
            
            # 6. Controle de requisições
            time.sleep(3) 

        except Exception as e:
            print(f"Ocorreu um erro: {e}")