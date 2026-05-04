"""
Para um da turma de Desenvolvimento de Sistemas, a equipe está programando
drones autônomos para inspecionar os telhados e painéis solares das unidades do
SENAI. O maior risco é os drones baterem no ar. Você precisa criar a lógica de
alerta de proximidade.

Regras
· Crie dois vetores de 3 posições (x, y, z) representando as coordenadas
espaciais reais de Drone A e Drone B no espaco aereo da fábrica.
· Calcule a distância Euclidiana entre os dois drones de forma vetorizada
usando a funçao de norma do NumPy (np.linalg.norm), que aplica o conceito:

d = √(    (Xb - Xa)^2   +   (Yb - Ya)^2   +   (Zb - Za)^2)     )

· Se a distância for inferior a 2.5 metros, acione o print("ALERTA DE
COLISÃO").

"""
import numpy as np
import random

droneA = np.random.randint(0, 10, size=3)
droneB = np.random.randint(0, 10, size=3)

distancia = np.linalg.norm(droneB - droneA)

print(f"Posição do Drone A: {droneA}")
print(f"Posição do Drone B: {droneB}")
print(f"\nDistância entre os drones: {distancia:.2f}")

if distancia < 2.5:
    print("ALERTA DE COLISÃO")



