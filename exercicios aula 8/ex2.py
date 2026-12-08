# 2)Crie um programa em Python que permita cadastrar alguns produtos e suas respectivas quantidades em estoque.
# O programa deverá:
# Solicitar o nome dos produtos.
# Armazenar os nomes em uma lista chamada produtos.
# Solicitar a quantidade em estoque de cada produto.
# Armazenar as quantidades em uma lista chamada quantidades.

# Utilizar try e except para tratar entradas inválidas.
# Utilizar raise para gerar erros personalizados quando:
#     A quantidade informada for negativa.
#     A quantidade informada for maior que 1000.
#     O nome do produto estiver vazio.

# Exibir todos os produtos e suas respectivas quantidades.
# Calcular e exibir o total de produtos em estoque.
# Para sair do programa perguntar ao usuário se deseja cadastrar um novo produto

produtos = []
quantidade = []

while True:
    produtos.append(input("Digite o produto que deseja adicionar: "))
    quantidade.append(int(input("Digite a quantidade do produto: ")))

    while True:
        try:
            encerrar = input("Deseja continuar?\n S / N ")
            if encerrar not in ["S", "N"]:
                raise ValueError ("Digite apenas 'S' ou 'N'")

            
            
        except ValueError as erro:
            print (f"Erro: {erro}")

    if encerrar == "S":
        break

