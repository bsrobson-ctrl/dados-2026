# maiores = 0
# menores = 0
# total = 0
# idade = int(input("Digite uma idade: \n (digite zero para parar)"))

# while idade == 0:
#     total = total + 1
#     idade = int(input("Digite uma idade: \n (digite zero para parar)"))
#     if idade >= 18:
#         maiores = maiores + 1
#     else:
#         menores = menores + 1

# print (f"total: {total}\n maiores: {maiores}\n menores: {menores}")

maior = 0
menor = 0
i = 0
quantidade = int(input("Quantas pessoas você deseja digitar: "))

for i in range(1,quantidade + 1):
    idade = int(input(f"Escreva a idade da pessoa: "))
    if idade >= 18:
        maior += 1
    else:
        menor += 1
        
print(f"{maior} pessoas são maiores de 18 anos\n {menor} pessoas são menores de idade.")