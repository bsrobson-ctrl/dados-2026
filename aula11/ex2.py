usuario = {
    "nome": "Jorge",
    "idade": 18,
}

def apresentar (nome,idade):
    print (f"Seu nome é: {nome}")
    print (f"sua idade é: {idade}")

apresentar(usuario ["nome"], usuario ["idade"])
apresentar (**usuario) #maneira de imprimir todos os valores do dicionáro, com dois **

