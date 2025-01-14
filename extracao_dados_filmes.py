import pandas as pd

# Extrai os dados da tabela a partir do link
tabelas = pd.read_html("https://pt.wikipedia.org/wiki/Lista_de_filmes_de_maior_bilheteria")
# Pegando a primeira tabela da lista
tabela = tabelas[0]

# FILTRO A TABELA COM AS COLONAS QUE eU QUERO
tabela_filtrada = tabela[["Diretor(a)", "Bilheteria (US$)"]]

# Trato os meus dados e transformo em valores numéricos
# Removendo espaços em branco e pontos antes da conversão para int64
tabela_filtrada["Bilheteria (US$)"] = tabela_filtrada["Bilheteria (US$)"].str.replace(" ", "").str.replace(".", "", regex=False).astype("int64") 
print(tabela_filtrada)
tabela_filtrada.info() 
# Faço o agrupamento por diretor
tabela_filtrada.groupby("Diretor(a)").sum()