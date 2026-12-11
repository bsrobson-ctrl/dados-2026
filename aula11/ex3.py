#zip - combina duas listas:

nomes = ["Alice", "Bob", "Charlie"]
idades = [25, 30, 35]

# for nome, idade in zip(nomes, idades):
#     print(f"{nome} tem {idade} anos.")

#'dict' para converter em dicionário
dicionario = dict(zip(nomes,idades))
print(dicionario)

#'tuple' para coverter em tupla
tupla = tuple(zip(nomes, idades))
print (tupla)

#'list' para converter em lista
lista = list(zip(nomes, idades))
print (lista)