"""
CONSTANTE = "Variáveis" que não vão mudar
Muitas condições no mesmo if (ruim)
    <- Contagem de complexidade (ruim)
"""
# Constantes (variáveis que não mudam)
RADAR_1 = 60  # Velocidade máxima permitida pelo radar 1
LOCAL_1 = 100  # Localização do radar 1
RADAR_RANGE = 1  # Alcance de detecção do radar 1

# Variáveis
velocidade = 61  # Velocidade atual do carro
local_carro = 120  # Local atual do carro na estrada

# Verificações
if LOCAL_1 - RADAR_RANGE <= local_carro <= LOCAL_1 + RADAR_RANGE:
    if velocidade > RADAR_1:
        print('Carro multado em radar 1')
    else:
        print('Carro passou no radar 1, dentro do limite de velocidade')
else:
    print('Carro fora do alcance do radar 1')
