# nome ='arthur'
# altura = 1.88
# peso = 90
# imc = peso/ (altura**2)

# print(nome,'tem',altura, 'pesa' ,peso, 'quilos e seu IMC é', imc )

a = float(input('Digite sua altura em metros: '))
p = float(input('Digite seu peso em kg: '))
imc = p / (a**2)
print(f'Seu IMC é: {imc:.2f}')
