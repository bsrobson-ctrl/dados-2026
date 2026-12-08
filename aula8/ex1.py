try:
    numero = int(input("Digite um número: "))
    print (100/numero)
except ZeroDivisionError: #exemplo de classe de erro. Nesse caso, o erro só será acusado se for devido a classe definida
    print ("Não é possível dividir por zero")
except Exception: #classe genérica de erro
    print ("Erro. Tente novamente")

print("Fim")

#em caso de mais de um tipo de erro, é necessário usar a classe