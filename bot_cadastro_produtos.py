#PYAUTOGUI.PRESS = Pressiona tecla
#PYAUTOGUI.WRITE = Escreve algo
#PYAUTOGUI.CLICK = Clica em algo
#PYAUTOGUI.SLEEP = Espera
import pyautogui    
import time


pyautogui.PAUSE = 0.5 
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

pyautogui.click(x=1221, y=518) #Clica no campo de pesquisa do chrome
pyautogui.press("enter") 
time.sleep(2) 

# Passo 1: Entrar no sistema da empresa 
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login") 
pyautogui.press("enter")
time.sleep(2) # Esperar 2 segundos

# #Fazer Login
pyautogui.click(x=879, y=369) #Encontrar o campo de email
pyautogui.write("teste@gmail.com") #Escrever o email

pyautogui.press("tab") # Passar para o campo de senha
pyautogui.write("123456")

pyautogui.press("tab") # Passar para o botão "Logar"
pyautogui.press("enter")

# importar a base de dados dos produtos   
# pip install pandas openpyxl
import pandas as pd

tabela = pd.read_csv("produtos.csv")
print(tabela)

time.sleep(2)

# passo 4: cadastrar 1 produto 
for linha in tabela.index:

    pyautogui.click(x=800, y=248) # CLICA NO 1 CAMPO
    #codigo
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(str(codigo))
    pyautogui.press("tab")

   # marca
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(str(marca))
    pyautogui.press("tab")

    # tipo
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(str(tipo))
    pyautogui.press("tab")

    # categoria
    categoria = tabela.loc[linha, "categoria"]
    pyautogui.write(str(categoria)) # str -> string -> texto
    pyautogui.press("tab")

    #preco
    preco_unitario = tabela.loc[linha, "preco_unitario"]
    pyautogui.write(str(preco_unitario))
    pyautogui.press("tab")

    # custo
    custo = tabela.loc[linha, "custo"]
    pyautogui.write(str(custo))
    pyautogui.press("tab")

    # obs
    obs = str(tabela.loc[linha, "obs"])
    # se a obs nao for vazia
    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab")
    pyautogui.press("enter") # cadastra o produto (botao enviar)

    # numero positivo = scroll para cima
    # numero negativo = scroll para baixo
    pyautogui.scroll(10000)
# Passo 5: Repetir o processo de cadastro até o fim
# nan = not an number / valor vazio em uma base de dados

