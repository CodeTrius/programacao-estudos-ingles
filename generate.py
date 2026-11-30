import requests
import json
import pandas as pd
import os
import re
import time

# ---------------- CONFIG ----------------
url = "http://localhost:11434/api/generate"
modelo = "llama3"
topico = "Present Perfect"

total_questoes = 10
por_lote = 5
nome_arquivo = "banco_de_questoes.xlsx"

# ---------------------------------------

todas_questoes = []
dificuldades = ["Fácil", "Média", "Difícil"] # <-- NOVA LISTA

print(f"Iniciando geração de {total_questoes} questões...")

for i in range(total_questoes // por_lote):
    # A mágica da alternância: Lote 1 é Fácil, 2 é Média, 3 é Difícil, 4 volta pra Fácil...
    nivel_atual = dificuldades[i % len(dificuldades)] 
    
    print(f"\n📦 Lote {i+1} | Nível focado: {nivel_atual}...")

    prompt = f"""
    You are an English teacher.

    Generate EXACTLY {por_lote} NEW multiple-choice questions about '{topico}'.
    The difficulty level for ALL questions in this batch must be: {nivel_atual.upper()}.

    Return ONLY a valid JSON array. No text before or after JSON.
    Keys must be strictly lowercase. Do NOT skip the 'explicacao' field.

    Example of the EXACT format you MUST follow for EVERY question:
    [
      {{
        "dificuldade": "{nivel_atual}",
        "tema": "{topico}",
        "enunciado": "She ___ to the park yesterday.",
        "opcao_a": "go",
        "opcao_b": "goes",
        "opcao_c": "went",
        "opcao_d": "gone",
        "resposta_correta": "went",
        "explicacao": "The sentence is in the simple past tense, indicated by 'yesterday'.",
        "Dificuldade": "Fácil"
      }}
    ]
    """

    payload = {
        "model": modelo,
        "prompt": prompt,
        "format": "json",
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_ctx": 4096
        }
    }

    try:
        resposta = requests.post(url, json=payload)

        if resposta.status_code != 200:
            print(f"❌ Erro HTTP: {resposta.status_code}")
            continue

        texto_ia = resposta.json().get("response", "")

        # DEBUG (opcional)
        # print(texto_ia)

        # -------- LIMPEZA DO JSON --------
        match = re.search(r"\[.*\]", texto_ia, re.DOTALL)

        if not match:
            print("⚠️ JSON inválido, pulando lote...")
            continue

        json_limpo = match.group(0)

        lote = json.loads(json_limpo)

        if isinstance(lote, dict):
            lote = [lote]

        # -------- NORMALIZAÇÃO --------
        for q in lote:
            q = {k.lower(): v for k, v in q.items()}
            todas_questoes.append(q)

        print(f"✅ {len(lote)} questões adicionadas")

        # -------- BACKUP A CADA 5 LOTES --------
        if i % 5 == 0:
            df_temp = pd.DataFrame(todas_questoes)
            df_temp.to_excel("backup.xlsx", index=False)
            print("💾 Backup salvo")

        # pequena pausa para estabilidade
        time.sleep(0.5)

    except Exception as e:
        print(f"❌ Erro no lote: {e}")
        continue

# -------- FINALIZAÇÃO --------
print("\n📊 Salvando arquivo final...")

df = pd.DataFrame(todas_questoes)

# garantir ordem das colunas
ordem_colunas = [
    'tema', 'enunciado', 'opcao_a', 'opcao_b',
    'opcao_c', 'opcao_d', 'resposta_correta', 'explicacao','dificuldade',
]

df = df.reindex(columns=ordem_colunas)

# nomes bonitos no Excel
df.columns = [
    'Tema', 'Enunciado', 'Opção A', 'Opção B',
    'Opção C', 'Opção D', 'Resposta Correta', 'Explicação', 'Dificuldade'
]

# se já existir, concatena
if os.path.exists(nome_arquivo):
    df_antigo = pd.read_excel(nome_arquivo)
    df_final = pd.concat([df_antigo, df], ignore_index=True)
else:
    df_final = df

df_final.to_excel(nome_arquivo, index=False, engine='openpyxl')

print("🎉 FINALIZADO COM SUCESSO!")
print(f"Total de questões: {len(df_final)}")