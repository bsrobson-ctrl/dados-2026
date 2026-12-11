def soma (a,b):
    return a+b

resultado = soma (20,40)
print(resultado)

#parâmetros nomeados:
def cadastro (nome, idade):
    print (nome, idade)

cadastro(nome="roberto",idade=20)

#Parâmetros com valor default:
def saudar(nome="Visitante"):
    print(nome)

saudar () #sem valor definido, sai o valor padrão
saudar ("bruno") #definindo o valor, ele substitui o padrão