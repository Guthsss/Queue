import time
import random
import matplotlib.pyplot as plt


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


# 1. AUMENTAMOS OS TAMANHOS: Agora vai até 25.000 elementos!
# (Atenção: Os últimos tamanhos vão demorar alguns segundos para rodar)
tamanhos = [1000, 5000, 10000, 15000, 20000, 25000]

tempos_aleatorios = []
tempos_ordenados = []
tempos_invertidos = []

print("Iniciando testes com cargas pesadas. Aguarde, pois as últimas listas vão demorar...\n")

for tamanho in tamanhos:
    lista_aleatoria = [random.randint(0, 100000) for _ in range(tamanho)]
    lista_ordenada = list(range(tamanho))
    lista_invertida = list(range(tamanho, 0, -1))

    # 2. USAMOS PERF_COUNTER para maior precisão
    # --- Testando Valores Aleatórios ---
    inicio = time.perf_counter()
    insertion_sort(lista_aleatoria)
    tempos_aleatorios.append(time.perf_counter() - inicio)

    # --- Testando Valores Ordenados ---
    inicio = time.perf_counter()
    insertion_sort(lista_ordenada)
    tempos_ordenados.append(time.perf_counter() - inicio)

    # --- Testando Valores Invertidos ---
    inicio = time.perf_counter()
    insertion_sort(lista_invertida)
    tempos_invertidos.append(time.perf_counter() - inicio)

    print(f"Tamanho: {tamanho:5d} | Aleatório: {tempos_aleatorios[-1]:.4f}s | Pior Caso: {tempos_invertidos[-1]:.4f}s")

# --- Criando o gráfico ---
plt.figure(figsize=(12, 7))

plt.plot(tamanhos, tempos_aleatorios, marker='o', linestyle='-', color='blue', label='Valores Aleatórios (Caso Médio)',
         linewidth=2)
plt.plot(tamanhos, tempos_invertidos, marker='s', linestyle='-', color='red', label='Valores Invertidos (Pior Caso)',
         linewidth=2)
plt.plot(tamanhos, tempos_ordenados, marker='^', linestyle='-', color='green', label='Já Ordenados (Melhor Caso)',
         linewidth=2)

plt.title('Tempo de Execução do Insertion Sort (Cargas Altas)', fontsize=14)
plt.xlabel('Número de Elementos (N)', fontsize=12)
plt.ylabel('Tempo de Execução (Segundos)', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)

plt.show()