import random
import string

# Função para gerar uma senha aleatória
def password_generator(len_pass=8):  
    ascii_options = string.ascii_letters
    number_options = string.digits
    punt_options = string.punctuation
    all_options = ascii_options + number_options + punt_options  

    password_user = ""  # Inicializa a senha como uma string vazia

    # Gera caracteres aleatórios até atingir o comprimento desejado
    for i in range(0, len_pass):
        digit = random.choice(all_options)  
        password_user += digit  

    return password_user 

choice_user = input("Quantos dígitos na senha deseja? ")

# Verifica se a entrada do usuário é um número válido
if choice_user.isdigit():
    choice_user = int(choice_user)  # Converte a entrada para um número inteiro
else:
    print("Opção inválida!")  
    quit()  

response = password_generator(len_pass=choice_user)

print(f"Senha gerada:\n{response}")
