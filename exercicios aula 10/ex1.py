# Faça um programa para imprimir:
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# ...
# n n n n n n n n
# Para um n informado pelo usuário. Use uma função que receba um valor n inteiro e imprima até a n-ésima linha.

# n = int(input("Digite um número: "))

# def mostrar_linha(n):
#     for i in range(1, n+1):
#         linha = "" 
#         for coluna in range(i):
#             linha += f"{i}"
#         print (linha)
# mostrar_linha(n)

def imprimir_piramide(n):
    for i in range(1, n + 1):
        print((str(i) + " ") * i)


valor = int(input("Digite um número inteiro: "))
imprimir_piramide(valor)