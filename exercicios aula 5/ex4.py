# palavra = input("Digite uma palavra: ")
# pal_nova = ""

# for i in range(palavra, -1):
#     i = pal_nova
#     print (pal_nova)

#ENTRADA
palavra = str(input("Digite uma palavra: ")).lower()
invertida = ""

#ESTRUTURA DE REPETIÇÃO
for i in range(len(palavra) - 1, -1, -1):
    invertida += palavra[i]

#CONDICIONAL
if invertida == palavra:
    print(f"A palavra {palavra} é um palíndromo.")
else:
    print(f"A palavra {palavra} não é um palíndromo.")