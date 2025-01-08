import random

user_points = 0
computer_points = 0

options = ["r", "p", "t"]
option_names = {"r": "Pedra", "p": "Papel", "t": "Tesoura"}

while True:
    user_choice = input("Escolha R(Pedra), P(Papel), T(Tesoura) ou S(Sair): ").lower()

    if user_choice == "s":
        print("Jogo encerrado!")
        print(f"Pontuação Final - Você: {user_points}, Computador: {computer_points}")
        break

    if user_choice not in options:
        print("Escolha inválida! Tente novamente.")
        continue

    computer_choice = random.choice(options)

    print(f"Você escolheu: {option_names[user_choice]}")
    print(f"O computador escolheu: {option_names[computer_choice]}")

    if user_choice == computer_choice:
        print("Empate!")
    elif (user_choice == "r" and computer_choice == "t") or \
         (user_choice == "p" and computer_choice == "r") or \
         (user_choice == "t" and computer_choice == "p"):
        print("Você venceu esta rodada!")
        user_points += 1
    else:
        print("Você perdeu esta rodada!")
        computer_points += 1

    print(f"Pontuação - Você: {user_points}, Computador: {computer_points}")
    print("-" * 30)
