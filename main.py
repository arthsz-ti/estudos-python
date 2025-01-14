from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time

# Configurar o WebDriver com opções para ignorar erros de SSL
options = Options()
options.add_argument('--ignore-certificate-errors')
options.add_argument('--allow-running-insecure-content')

# Inicializar o WebDriver
driver = webdriver.Chrome(options=options)
driver.get("https://www.coingecko.com/pt/")
driver.implicitly_wait(10)

# Mudança de moeda base para BRL
driver.execute_script('Modal.show("currency_selector")')
driver.find_element(By.CSS_SELECTOR, 'div[data-iso-code="brl"]').click()

# Mudança de paginação para 300 itens por página
driver.find_element(By.CSS_SELECTOR, 'div.gecko-pagination-selector button').click()
driver.find_element(By.CSS_SELECTOR, 'span[data-url="/pt?items=300"]').click()

# Lista para armazenar os dados coletados
dados_coletados = []

# Loop para navegar pelas páginas
while True:
    # Pausa para carregamento completo da página
    time.sleep(5)
    
    # Extrair a tabela da página atual
    df = pd.read_html(driver.page_source, thousands='.', decimal=',')[0]
    
    # Renomear as colunas da tabela
    df.columns = [
        'favorito', 'id', 'moeda', 'acao', 'preco',
        'variacao_1hr', 'variacao_24hr', 'variacao_7d', 'variacao_30d',
        'volume_24h', 'capitalizacao_de_mercado', 'fdv',
        'fdv_sobre_capitalizacao', 'grafico_variacao'
    ]
    
    # Adicionar os dados à lista
    dados_coletados.append(df)
    
    # Tentar clicar no botão "próxima página"
    try:
        next_button = driver.find_element(By.CSS_SELECTOR, 'a[aria-label="next"]')
        next_button.click()
    except NoSuchElementException:
        print("Última página alcançada.")
        break

# Fechar o navegador
driver.quit()

# Combinar todos os DataFrames em um único DataFrame
df_final = pd.concat(dados_coletados, ignore_index=True)

# Exportar os dados para arquivos CSV e Excel
df_final.to_csv('Criptomoedas.csv', index=False, sep=';', encoding='utf-8')
df_final.to_excel('Criptomoedas.xlsx', index=False, engine='openpyxl')

print("Dados exportados com sucesso!")
