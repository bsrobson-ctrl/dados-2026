matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print (matriz [2][2])

for linha in matriz:
    for elemento in linha:
        print (elemento) #imprime cada elemento da matriz

matriz.append([10,20,30])
print(matriz)

# para adicionar nova coluna ao final
nova_coluna = [10, 11, 12]
matriz.extend(nova_coluna)
print(matriz)