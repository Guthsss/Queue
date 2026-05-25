pilha = []

def is_empty(pilha) -> bool:
    return len(pilha) == 0

def push(elemento):
    pilha.append(elemento)

print("Vazia", is_empty(pilha))

pilha.append("Prato 1")
pilha.append("Prato 2")
pilha.append("Prato 3")
push("Prato 4")
push("Prato 5")

print(pilha)

topo_pilha = pilha.pop()
print(topo_pilha)
print(pilha)
print("Vazia", is_empty(pilha))