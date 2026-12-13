nome = input("Qual o seu nome: ")
print(f'O seu nome é {nome}')

idade = int(input('Qual a sua idade? '))
print(f'A sua idade é {idade}')

if idade >= 18:
    print("Você é maior de idade")
    
elif idade <= 18:
        print("Você é menor de idade")