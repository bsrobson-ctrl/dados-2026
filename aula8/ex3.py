import traceback #bibloteca para mostrar o erro detalhado

try:
    idade = int(input("Digite sua idade: "))
    if idade < 0 or idade >130:
        print ("Digite uma idade válida")
    else:
        print (f"Sua idade: {idade}")
except ValueError :
    print ("Idade deve ser número")
    traceback.print_exc() #função que mostra o erro detalhado, mostrando a linha do erro e o tipo de erro

#modo usando a função raise. O raise é usado para lançar uma exceção, que pode ser capturada por um bloco try-except. Ele é útil quando você quer sinalizar que algo deu errado em seu código e deseja que o fluxo de execução seja interrompido.
try:
    idade = int(input("Digite sua idade: "))
    if idade < 0 or idade >130:
        raise ValueError ("Digite uma idade válida")

    print (f"Sua idade: {idade}")
except ValueError as erro :
    if "invalid literal for int()" in str(erro):
        print ("Idade deve ser número")
    else:
        print ("Erro:", erro)