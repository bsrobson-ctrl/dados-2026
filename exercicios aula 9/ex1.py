# 1)Analise a tupla
# numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)
# Faça um programa que informe:
# Quantidade de elementos:
# Maior número:
# Menor número:
# Soma:
# Média:
# Quantidade de pares:
# Quantidade de ímpares:
# Quantidade de números maiores que 20:
# Quantidade de números menores que 10:

numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

print(len(numeros))
print(max(numeros))
print(min(numeros))
print(sum(numeros))
print(sum(numeros)/len(numeros))

pares = 0
impares = 0
maiores_20 = 0
menores_10 = 0
for n in numeros:
    if n%2==0:
        pares += 1
    else:
        impares +=1

    if n > 20:
        maiores_20 +=1

    if n < 10:
        menores_10 +=1


print (f"Quantidade de números pares: {pares}")
print (f"Quantidade de números ímpares: {impares}")
print (f"Quantidade de números maiores de 20: {maiores_20}")
print (f"Quantidade de números menores de 10: {menores_10}")