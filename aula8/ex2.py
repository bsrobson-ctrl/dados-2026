posicao = int(input("Digite a posição que você deseja exibir: "))

try:
    numeros = [1, 2, 3, 4, 5]
    print (numeros[posicao])
except IndexError:
    print("Essa posição não exista na lista")
finally: #executado independente se houver erro ou não
    print("Feche os arquivos, e encerre a conecção com o banco de dados")

print ("Fim de programa")