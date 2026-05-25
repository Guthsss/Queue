import random
import timeit
import matplotlib.pyplot as plt

from script import insertion_sort


def criar_array_aleatorio(n):
    return [random.randint(1, 1300) for _ in range(n)]

def gerar_grafico(array):

    lista_tempo_bubblesort = []
    lista_tempo_insertion = []
    lista_elementos = []

    for i in range(10, 100, 10):

        print("Número Elemte: ", i)

        lista_atual = criar_array_aleatorio(i)
        lista_elementos.append(i)

        lista_tempo_insertion.append(timeit.timeit(lambda: insertion_sort(lista_atual)))

        plt.plot(lista_elementos, lista_tempo_insertion)
        plt.title("Gráfico de exemplo")
        plt.xlabel("Elementos")
        plt.ylabel("Tempo")
        plt.show()

def bubble_sort(array):
    n = len(array)
    for i in range(n):
        for j in range(0, n-i-1):
            if array[j] > array[j+1] :
                array[j], array[j+1] = array[j+1], array[j]

def insertion_sort(array):
    n = len(array)
    for i in range(1, n):
        key = array[i]
        j = i - 1
        while j >= 0 and key < array[j] :
                array[j + 1] = array[j]
                j -= 1
        array[j + 1] = key



