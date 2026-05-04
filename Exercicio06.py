"""
Na disciplina de PWBE, os alunos estão programando a lógica de uma câmera de
esteira. A câmera captura imagens em tons de cinza e as converte em matrizes
numéricas. O objetivo é identificar se uma engrenagem está posicionada
corretamente no centro da esteira antes de o robô descer para pegá-la.

Regras:

· Gere uma matriz 8x8 de números inteiros aleatórios (0 a 255), representando
os pixels da imagem capturada.
· Faça um recorte (slicing) para extrair apenas a "região de interesse": uma
sub-matriz 4x4 exatamente do centro da imagem original.
· Calcule a média de intensidade dos pixels apenas dessa região central. Se a
média for maior que 120, exiba "Engrenagem centralizada e detectada". Caso
contrario, "Area vazia ou peca desalinhada".
"""
import numpy as np


matriz = np.random.randint(0, 256, (8,8))


# linhas para colunas (comeca em 0)
# centro da matriz
# [2, 2]  [2, 3]  [2, 4]  [2, 5]
# [5, 2]  [5, 3]  [5, 4]  [5, 5]
submatriz = matriz[2:6, 2:6]


print(f"Matriz: \n{matriz}")
print(f"\n\nSubmatriz: \n{submatriz}")

media = np.mean(submatriz)
print(f"\nMedia da sub-matriz: {media:.2f}")
if media > 120:
    print("Engrenagem centralizada e detectada")
else:
    print("Area vazia ou peça desalinhada")
