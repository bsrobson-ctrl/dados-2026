notas = [6.2, 9.1, 5.2, 8.3]
soma = 0
j = -1

for i in notas:
    soma = soma + i
    j = j + 1
    print (f"Nota {j} = {notas[j]}")

media = soma / (len(notas))
print(f"Média: {media}")