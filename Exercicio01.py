"""
Você é o desenvolvedor responsável por monitorar uma injetora de plástico em uma
fábrica inteligente (Indústria 4.0). A máquina recebeu um novo sensor loT que
registra a temperatura do canhão de injeção. Se a temperatura oscilar muito ou
passar do limite, o lote de polímero pode ser perdido. Seu gerente de produção
pediu um script rápido para analisar o relatório de leitura do último ciclo.

Regras:

· Gere um vetor NumPy com 30 valores aleatórios reais representando as
temperaturas registradas em um mês (valores entre 20C e 80C).
· Exiba a temperatura máxima, mínima e a média mensal sem usar laços for ou
while (utilize as funcoes nativas do NumPy).
· Identifique e exiba quantas vezes a temperatura ultrapassou o limite de
segurança de 75C, criando um sub-vetor apenas com essas temperaturas
críticas.

"""


import numpy as np
import random as rdm

LIMITE = 75
temperaturas = np.round(np.random.uniform(20, 80, 30), 2)

temp_max = temperaturas.max()
temp_min = temperaturas.min()
media_temperaturas = np.mean(temperaturas)

temp_criticas = temperaturas[temperaturas > LIMITE]
qtd_criticas = len(temp_criticas)

print(f"Temperaturas registradas: \n{temperaturas}")
print(f"\nTemperatura máxima: {temp_max}°")
print(f"\nTemperatura mínima: {temp_min}°")
print(f"\nMédia das temperatura: {media_temperaturas:.2f}°")
print(f"\nTemperaturas crítica: {temp_criticas}")
print(f"Quantas vezes atingiu temperaturas críticas: {qtd_criticas}")









