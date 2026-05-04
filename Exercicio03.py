"""
A equipe de Desenvolvimento de Sistemas está criando um modelo de Inteligência
Artificial para prever quando um motor industrial vai quebrar (manutenção preditiva).
O problema é que os dados chegam em escalas muito diferentes (ex: rotação vai de
0 a 3000 RPM, enquanto a vibração vai de 1 a 10). Para que a IA funcione
corretamente, você recebeu a tarefa de criar o pipeline de pré-processamento que
padroniza os dados dos sensores.

Regras:

. Escreva um script que receba um vetor NumPy preenchido com 10 números
inteiros aleatorios de 1 a 100.
· Aplique a fórmula de normalização Min-Max de forma vetorizada (sem laços
de repetiçao) para que todos os valores fiquem em uma escala matemática
exata entre 0 e 1:

Xnorm = (x - xmin) / (xmax - xmin)
"""

import numpy as np
import random

vetor = np.random.randint(1, 100, size=10)
print(vetor)

Xmin = vetor.min()
Xmax = vetor.max()
Xnorm = (vetor - Xmin) / (Xmax - Xmin)
print(f"\nValores normalizados: \n{np.round(Xnorm, 3)}")


