"""
Você está programando o sistema de visão computacional de um braço robótico que
separa peças em uma esteira. O sensor da câmera óptica frequentemente sofre com
interferências eletromagnéticas do chão de fábrica, gerando "ruídos" na imagem
(representados no sistema por valores elétricos negativos). Antes que o algoritmo de
reconhecimento tente identificar a peça, você precisa aplicar um filtro de limpeza
digital na matriz de pixels.

Regras:

· Gere uma matriz 3x3 com valores inteiros aleatórios entre -10 e 10.
· Calcule e exiba a soma da diagonal principal e da diagonal secundária.
· Substitua todos os valores negativos da matriz por zero (simulando a filtragem
de um sinal digital com ruído). Exiba a matriz antes e depois da
transformação.
"""
import numpy as np
import random as rdm

# matriz
matriz = np.random.randint(-10, 10, (3,3))

soma_principal = np.trace(matriz)
soma_secundaria = np.trace(np.fliplr(matriz))
                            #flip (inverter) lr (left to right)

soma_diagonais = soma_principal + soma_secundaria

nova_matriz = np.where(matriz < 0, 0, matriz)


print(f"Matriz original (com ruido): \n{matriz}")
print(f"\nSoma das diagonais: {soma_diagonais}")
print(f"\nMatriz filtrada: \n{nova_matriz}")

