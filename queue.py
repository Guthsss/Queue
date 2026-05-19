class Queue:
    """
    Uma estrutura de dados Fila (Queue) que segue o princípio FIFO (First-In-First-Out).
    Implementada utilizando uma lista padrão do Python.
    """

    def __init__(self, max_size=None):
        """
        Cria uma fila vazia.

        Parâmetros:
            max_size (int, opcional): O tamanho máximo da fila.
            Se for None, a fila é ilimitada.
        """
        self._items = []
        self._max_size = max_size

    def enqueue(self, item):
        """
        Adiciona um item no final da fila.
        """
        if self.is_full():
            raise OverflowError("A fila está cheia. Não é possível adicionar mais elementos.")
        self._items.append(item)

    def dequeue(self):
        """
        Remove e retorna o primeiro item da fila.
        """
        if self.is_empty():
            raise IndexError("A fila está vazia. Não há elementos para remover.")
        return self._items.pop(0)

    def peek(self):
        """
        Retorna o primeiro item da fila sem removê-lo.
        """
        if self.is_empty():
            raise IndexError("A fila está vazia. Não há elementos para visualizar.")
        return self._items[0]

    def is_empty(self):
        """
        Verifica se a fila está vazia.
        """
        return len(self._items) == 0

    def is_full(self):
        """
        Verifica se a fila está cheia.
        """
        if self._max_size is None:
            return False
        return len(self._items) >= self._max_size

    def size(self):
        """
        Retorna o número de elementos atuais na fila.
        """
        return len(self._items)

    def clear(self):
        """
        Esvazia a fila completamente.
        """
        self._items = []


def run_tests():
    print("Iniciando bateria de testes...\n")

    q1 = Queue()
    q1.enqueue(10)
    q1.enqueue(20)

    assert q1.size() == 2, "Falha no tamanho da fila."
    assert q1.peek() == 10, "Falha no peek."
    print("Teste 1 (Operações básicas) - PASSOU")

    removido = q1.dequeue()

    assert removido == 10, "Falha no valor removido."
    assert q1.size() == 1, "Falha na atualização do tamanho."

    q1.dequeue()

    assert q1.is_empty() is True, "Falha: a fila deveria estar vazia."
    print("Teste 2 (Dequeue e estado vazio) - PASSOU")

    try:
        q1.dequeue()
        assert False, "Deveria ter lançado IndexError."
    except IndexError as e:
        assert str(e) == "A fila está vazia. Não há elementos para remover."
        print("Teste 3 (Exceção IndexError em fila vazia) - PASSOU")

    q2 = Queue(max_size=2)
    q2.enqueue("A")
    q2.enqueue("B")

    assert q2.is_full() is True, "Falha: a fila deveria constar como cheia."

    try:
        q2.enqueue("C")
        assert False, "Deveria ter lançado OverflowError."
    except OverflowError as e:
        assert str(e) == "A fila está cheia. Não é possível adicionar mais elementos."
        print("Teste 4 (Exceção OverflowError em fila cheia) - PASSOU")

    q2.clear()

    assert q2.is_empty() is True, "Falha: a fila deveria estar vazia após o clear."
    assert q2.size() == 0, "Falha: tamanho deveria ser 0."
    assert q2.is_full() is False, "Falha: a fila não deveria estar cheia após o clear."

    print("Teste 5 (Operação Clear) - PASSOU")

    print("\nTodos os testes foram executados com sucesso!")


if __name__ == "__main__":
    run_tests()