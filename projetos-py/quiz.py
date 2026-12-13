print("Seja muito bem vindo ao QUIZ!")
answer_user = input("Quer começar o jogo?" " Digite (SIM ou NAO) ")

if answer_user != "SIM":
    quit()

#CRIANDO A PONTUACAO:
score = 0

print("Vamos começar! \n")  
# PRIMEIRA PERGUNTA 
print("Primeira pergunta:")
print("Qual a capital da França? \n (A) Paris \n (B) Madrid \n (C) Berlim")
ansewer1 = input("Sua resposta: ")

if ansewer1 == "A":
    print("Parabéns, você acertou!")
    score += 1
else:
    print("Que pena, você errou!")

# SEGUNDA PERGUNTA
print("Segunda pergunta:")
print("Qual a capital da Espanha? \n (A) Lisboa \n (B) Madrid \n (C) Berlim")
ansewer2 = input("Sua resposta: ")

if ansewer2 == "B":
    print("Parabéns, você acertou!")
    score += 1
else:
    print("Que pena, você errou!")

# TERCEIRA PERGUNTA
print("Terceira pergunta:")
print("Qual a capital da Italia? \n (A) Veneza \n (B) Roma \n (C) Turim")
ansewer3 = input("Sua resposta: ")

if ansewer3 == "B":
    print("Parabéns, você acertou!")
    score += 1
else:
    print("Que pena, você errou!")

# VERIFICANDO A PONTUACAO
if score == 3:
    print("Parabéns, vocé acertou todas as perguntas!")
else:
    print("Que pena, vocé acertou apenas " + str(score) + " perguntas.")