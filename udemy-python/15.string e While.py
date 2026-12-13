"""
Iterando strings com while
"""
#         012345678910
# nome = 'Arthur Saraiva'  # Iteráveis
#         1110987654321


nome = 'Arthur Saraiva'  # Iteráveis

indice = 0
novo_nome = ''
while indice < len(nome):
    letra = nome[indice]
    novo_nome += f'5{letra}'
    indice += 1

novo_nome += '7'
print(novo_nome)