import pandas as pd
import numpy as np

# 1. Criação do DataFrame com os dados
bio = pd.DataFrame({
    "Gene": ["BRCA1", "TP53", "EGFR", "MYC"],
    "Expression": [2.3, 5.8, 3.1, 4.6]
})

# 2. Criação do objeto de estilo (Styler)
estilo_tabela = bio.style \
    .background_gradient(cmap="Greens", subset=["Expression"]) \
    .set_properties(**{
        "font-family": "monospace",
        "border": "1px solid #ddd",
        "padding": "10px",
        "text-align": "center"
    }) \
    .set_caption("🧬 Gene Expression Overview")

# 3. Geração do conteúdo HTML
html_output = estilo_tabela.to_html()

# 4. Salvando o conteúdo em um arquivo .html
nome_arquivo = "tabela_bio.html"
with open(nome_arquivo, "w", encoding="utf-8") as f:
    f.write(html_output)

print(f"Sucesso! O arquivo '{nome_arquivo}' foi gerado.")
print("Localize-o na pasta do projeto e abra-o com seu navegador para ver a tabela.")