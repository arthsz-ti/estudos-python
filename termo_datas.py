import json
import random 

# Abrindo o arquivo JSON com as datas e dicas
with open("words.json", encoding="utf-8") as f:
    words = json.load(f)

# Escolha aleatória da data pelo computador
choice_computer = random.choice(list(words.keys()))

print("Olá, seja bem-vindo ao jogo de adivinhação de datas!")
print("Adivinhe qual data o computador escolheu!")
print("Lembre-se: A data escolhida possui o dia, o mês e o ano.")

numero_user_choices = 5
win = False

while numero_user_choices > 0 and not win:
    print("\nDica: " + words[choice_computer])
    answer_user = input("Qual a data escolhida pelo computador? (Formato DDMMAAAA): ")
    print("#" * 20)

    if len(answer_user) != 8 or not answer_user.isdigit():
        print("Erro: Digite uma data válida no formato DDMMAAAA.")
        continue

    check = []
    pontuation = 0

    for i in range(8):
        if answer_user[i] == choice_computer[i]:
            check.append("✅")
            pontuation += 1
        else:
            check.append("❌")

    print("Resposta: \n") 
    print("|".join(check))
    print(" |".join(answer_user))
    print("#" * 23)

    if pontuation == 8:
        win = True

    numero_user_choices -= 1

if win:
    print("Parabéns, você ganhou!")
else:
    print("Que pena, você perdeu!")
    print("A data escolhida pelo computador era: " + choice_computer)
