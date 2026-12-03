texto = input("Digite a palavra: ")
texto_invertido = ""

for i in texto:
    texto_invertido = i + texto_invertido
    # print (texto_invertido)

if texto == texto_invertido:
    print (f"A palavra {texto} é um palíndromo")
else:
    print (f"A palavra {texto} não é um palíndromo")