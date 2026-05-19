# Queue

# Queue em Python

Este projeto implementa uma estrutura de dados do tipo **Fila**, também conhecida como **Queue**.

A fila segue o princípio **FIFO**:

> First-In, First-Out  
> O primeiro elemento que entra é o primeiro elemento que sai.

## Arquivos do projeto

Queue/
├── queue.py
├── README.md
└── .gitignore

## Funcionalidades

A classe `Queue` possui os seguintes métodos:

| Método | Descrição |
|---|---|
| `enqueue(item)` | Adiciona um item no final da fila |
| `dequeue()` | Remove e retorna o primeiro item da fila |
| `peek()` | Retorna o primeiro item sem removê-lo |
| `is_empty()` | Verifica se a fila está vazia |
| `is_full()` | Verifica se a fila está cheia |
| `size()` | Retorna a quantidade de itens na fila |
| `clear()` | Remove todos os itens da fila |

## Exemplo de uso

from queue import Queue

fila = Queue(max_size=3)

fila.enqueue("A")
fila.enqueue("B")
fila.enqueue("C")

print(fila.peek())
print(fila.dequeue())
print(fila.size())

Saída esperada:

A
A
2

## Como executar os testes

Para rodar os testes, execute:

python queue.py

## Saída esperada

Iniciando bateria de testes...

Teste 1 (Operações básicas) - PASSOU
Teste 2 (Dequeue e estado vazio) - PASSOU
Teste 3 (Exceção IndexError em fila vazia) - PASSOU
Teste 4 (Exceção OverflowError em fila cheia) - PASSOU
Teste 5 (Operação Clear) - PASSOU

Todos os testes foram executados com sucesso!

## Tratamento de erros

A fila lança exceções em dois casos:

- Ao tentar remover ou visualizar um elemento de uma fila vazia.
- Ao tentar adicionar um elemento em uma fila cheia.