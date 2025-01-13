from selenium import webdriver
import time

# Inicializa o navegador
navegador = webdriver.Chrome()

# Abre o site especificado
navegador.get("https://www.hashtagtreinamentos.com/")

# Maximiza a janela do navegador
navegador.maximize_window()

# Seleciona um elemento específico na página
botao_verde = navegador.find_element("class name", "botao-verde")

# Clica no botão selecionado
botao_verde.click()

# Seleciona múltiplos elementos com a mesma classe
listas_botoes_header = navegador.find_elements("class name", "header__titulo")

# Itera pelos elementos e clica no botão com o texto "Assinatura"
for botao in listas_botoes_header:
    if "Assinatura" in botao.text:
        botao.click()
        break

# Troca para a nova aba aberta
abas = navegador.window_handles
navegador.switch_to.window(abas[1])

# Acessa uma nova URL na aba atual
navegador.get("https://www.hashtagtreinamentos.com/curso-python")

# Preenche um formulário na página
campo_nome = navegador.find_element("id", "firstname")
campo_nome.send_keys("João")

campo_email = navegador.find_element("id", "email")
campo_email.send_keys("nXxH3@example.com")

# Preenche o campo de telefone
campo_telefone = navegador.find_element("id", "phone").send_keys("11999999999")

# Seleciona o botão de envio
botao_quero_clicar = navegador.find_element("id", "_form_2475_submit")

# Realiza um scroll até o botão de envio
navegador.execute_script("arguments[0].scrollIntoView({block: 'center'});", botao_quero_clicar)

# Espera manual - opção 1: pausa fixa
# time.sleep(3)

# Espera dinâmica - opção 2: aguarda até que o botão esteja clicável
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

espera = WebDriverWait(navegador, 10)
espera.until(EC.element_to_be_clickable(botao_quero_clicar))

# Clica no botão de envio
botao_quero_clicar.click()

# Aguarda 10 segundos antes de encerrar
time.sleep(10)
