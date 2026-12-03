palavra = str(input("Digite uma palavra: "))
contador = 0

for i in palavra:
    if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
        contador += 1

print(f"A palavra '{palavra}' tem {contador} vogais.")