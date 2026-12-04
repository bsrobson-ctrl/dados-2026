numeros = [10, 45 ,78,87, 29 ,91]

for i in numeros[:] :
    if i%2 != 1:
        numeros.remove(i)

print(f"{numeros}")