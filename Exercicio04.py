"""
O coordenador da planta de usinagem precisa de um painel digital (dashboard) para
acompanhar a eficiência de uma célula de manufatura. O setor possui 4 máquinas
CNC operando ininterruptamente ao longo de 3 turnos (manhã, tarde e noite). Para
automatizar o balanço diário de produção e calcular os bônus da equipe, o sistema
precisa cruzar rapidamente esses dados e identificar gargalos ou destaques.

Regras:
. Construa uma matriz 4x3 em NumPy, onde as linhas representam 4 máquinas
diferentes e as colunas representam a quantidade de peças produzidas nos 3
turnos.
· Preencha a matriz com valores inteiros gerados aleatoriamente entre 50 e
200.
· Calcule e exiba um vetor contendo o total produzido por cada máquina (soma
das linhas).
· Calcule e exiba um vetor contendo o total produzido em cada turno (soma das
colunas).
· Identifique e exiba qual máquina (índice da linha) teve a maior produção total.
"""
import numpy as np

matriz = np.random.randint(50, 201, (4,3))
    # linhas = máquinas
    # colunas = quantidade de peças produzidas nos 3 turnos

total_maquinas = matriz.sum(axis=1)   # maquinas (linha)
total_turnos = matriz.sum(axis=0)     # turnos (colunas_

maior_producao = np.argmax(total_maquinas)   # maior produção


print(f"Matriz: \n{matriz}")
print(f"\nTotal por máquina: \n{total_maquinas}")
print(f"\nTotal por turno: \n{total_turnos}")
print(f"\nMáquina com maior valor de produção: \n{maior_producao}")
