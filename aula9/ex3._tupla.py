funcionarios = (
    ("Ana", 5500),
    ("Bruno", 6000),
    ("Carla", 7000),
)

for f in funcionarios:
    print (f[1])

#Exercício: mostrar o total pago aos funcionários:
total = 0
for f in funcionarios:
    total = total + (f[1])

print (total)