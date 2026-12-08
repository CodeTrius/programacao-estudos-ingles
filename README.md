# programacao-estudos-ingles

Scripts Python para estudos de inglês.

Para executar ProjectEnglish.py, instale as dependências com `python -m pip install google-generativeai filelock`. Os novos lotes continuam a numeração do CSV existente.

Defina GEMINI_API_KEY para usar a integração com o Gemini. Forneça seus arquivos de entrada nos caminhos indicados por cada script.

## Por onde começar

- Abra [banco_de_questoes.xlsx](banco_de_questoes.xlsx) para consultar o material publicado.
- [generate.py](generate.py) conversa com o Ollama local, gera questões e atualiza o banco em Excel. O script usa [backup.xlsx](backup.xlsx) para gravações intermediárias. Use uma cópia das planilhas para experimentar.
- [ProjectEnglish.py](ProjectEnglish.py) é a alternativa com Gemini. Lê GEMINI_API_KEY do ambiente e grava exercicios_ingles.csv.
- [scraper.py](scraper.py) é um exemplo de leitura de página HTML. Execute `python scraper.py URL` com uma página que você tem autorização para consultar. Instale `requests` e `beautifulsoup4`; os seletores são ilustrativos e devem corresponder ao HTML da página.
