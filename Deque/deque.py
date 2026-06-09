from typing import Any

class Deque:
    """
    Uma implementação de uma estrutura de dados Deque (Double-Ended Queue) usando uma lista Python.
    Permite a inserção e remoção de elementos tanto no início quanto no fim.
    """

    def __init__(self) -> None:
        """Inicializa um Deque vazio."""
        self.__items: list[Any] = []

    def is_empty(self) -> bool:
        """
        Verifica se o Deque está vazio.
        :return: True se estiver vazio, False caso contrário.
        """
        return len(self.__items) == 0

    def size(self) -> int:
        """
        Retorna o número de elementos no Deque.
        :return: Quantidade de itens.
        """
        return len(self.__items)

    def insert_first(self, valor: Any) -> None:
        """
        Insere um elemento no início do Deque.
        :param valor: O elemento a ser inserido.
        """
        self.__items.insert(0, valor)

    def insert_last(self, valor: Any) -> None:
        """
        Insere um elemento no fim do Deque.
        :param valor: O elemento a ser inserido.
        """
        self.__items.append(valor)

    def remove_first(self) -> Any:
        """
        Remove e retorna o primeiro elemento do Deque.
        :return: O elemento removido ou None se o Deque estiver vazio.
        """
        if self.is_empty():
            print("Erro: Tentativa de remover do início de um Deque vazio.")
            return None
        return self.__items.pop(0)

    def remove_last(self) -> Any:
        """
        Remove e retorna o último elemento do Deque.
        :return: O elemento removido ou None se o Deque estiver vazio.
        """
        if self.is_empty():
            print("Erro: Tentativa de remover do fim de um Deque vazio.")
            return None
        return self.__items.pop()

    def first(self) -> Any:
        """
        Retorna o primeiro elemento do Deque sem removê-lo.
        :return: O primeiro elemento ou None se o Deque estiver vazio.
        """
        if self.is_empty():
            print("Aviso: Deque vazio. Não há primeiro elemento.")
            return None
        return self.__items[0]

    def last(self) -> Any:
        """
        Retorna o último elemento do Deque sem removê-lo.
        :return: O último elemento ou None se o Deque estiver vazio.
        """
        if self.is_empty():
            print("Aviso: Deque vazio. Não há último elemento.")
            return None
        return self.__items[-1]

    def invert(self) -> None:
        """Inverte a ordem dos elementos dentro do Deque."""
        self.__items.reverse()

    def __repr__(self) -> str:
        return f"Deque({self.__items})"


if __name__ == "__main__":
    print("--- Iniciando testes do Deque ---")
    d = Deque()

    print("Operação 1: insert_last(10)")
    d.insert_last(10)
    print(d)

    print("\nOperação 2: insert_first(5)")
    d.insert_first(5)
    print(d)

    print("\nOperação 3: insert_last(20)")
    d.insert_last(20)
    print(d)

    print(f"\nOperação 4: Tamanho atual = {d.size()}")

    print(f"Operação 5: Primeiro: {d.first()}, Último: {d.last()}")

    print(f"\nOperação 6: remove_first() -> {d.remove_first()}")
    print(d)

    print(f"Operação 7: remove_last() -> {d.remove_last()}")
    print(d)

    print("\nOperação 8: insert_first(15)")
    d.insert_first(15)
    print(d)

    print(f"Operação 9: remove_first() -> {d.remove_first()}")

    print(f"Operação 10: remove_last() -> {d.remove_last()}")

    print(f"Está vazio? {d.is_empty()}")

    print("\nOperação 11: Invertendo o deque")
    d.insert_last(1)
    d.insert_last(2)
    d.insert_last(3)
    print(f"Antes da inversão: {d}")
    d.invert()
    print(f"Depois da inversão: {d}")

    print("\nOperação extra (Tratamento de erro): Tentando remover de deque vazio")
    d.remove_first()
    d.remove_last()