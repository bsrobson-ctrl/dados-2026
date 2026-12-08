# 2)Crie um programa em Python utilizando um dicionário abaixo para armazenar os livros, seus autores e os anos de publicação.

# biblioteca = {
#     "Use a Cabeça Java": {
#         "autor": "Kathy Sierra",
#         "ano": 2002,
#         "status": "Disponível"
#     },
#     "O Pequeno Príncipe": {
#         "autor": "Antoine de Saint-Exupéry",
#         "ano": 1943,
#         "status": "Disponível"
#     },
#     "A Culpa é das Estrelas": {
#         "autor": "John Green",
#         "ano": 2012,
#         "status": "Disponível"
#     },
#     "1984": {
#         "autor": "George Orwell",
#         "ano": 1949,
#         "status": "Disponível"
#     },
#     "Extraordinário": {
#         "autor": "R. J. Palacio",
#         "ano": 2012,
#         "status": "Disponível"
#     }
# }

# O programa deverá:

# Exibir todos os livros cadastrados e suas informações.
# Permitir pesquisar um livro pelo título.
# Permitir cadastrar um novo livro.
# Permitir alterar o autor de um livro cadastrado.
# Permitir excluir um livro do dicionário.
# Exibir a quantidade total de livros cadastrados.

biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}

# # Exibir todos os livros cadastrados e suas informações.
print(biblioteca)

# # # Permitir pesquisar um livro pelo título.
print (list(biblioteca.keys()))
# # #ou, versão busca:
pesquisa = input("Digite o título do livro: ")

if pesquisa in biblioteca:

    print("Livro encontrado!")
    print("Autor:", biblioteca[pesquisa]["autor"])
    print("Ano:", biblioteca[pesquisa]["ano"])
    print("Status:", biblioteca[pesquisa]["status"])

else:

    print("Livro não encontrado.")

# Permitir cadastrar um novo livro.

titulo = input("Digite o título: ")

if titulo in biblioteca:

    print("Esse livro já está cadastrado.")

else:

    autor = input("Digite o autor: ")
    ano = int(input("Digite o ano: "))

    biblioteca[titulo] = {
        "autor": autor,
        "ano": ano,
        "status": "Disponível"
    }

    print("Livro cadastrado!")
    print (biblioteca)
    


# Permitir alterar o autor de um livro cadastrado.
alterar =  int(input("Digite a obra que deseja alterar o autor\n" "1- Use a Cabeça Java \n" "2 - O Pequeno Príncipe\n""3 -A Culpa é das Estrelas\n""4 - 1984\n""5 - Extraordinário\n""Sua escolha: "))
novo_autor = input("Digite o nome do atual do autor: ")

match alterar:
    case 1:
        biblioteca["Use a Cabeça Java"] ["autor"] = novo_autor
    case 2:
        biblioteca["O Pequeno Príncipe"] ["autor"] = novo_autor
    case 3:
        biblioteca["A Culpa é das Estrelas"] ["autor"] = novo_autor
    case 4:
        biblioteca["1984"] ["autor"] = novo_autor
    case 5:
        biblioteca["Extraordinário"] ["autor"] = novo_autor
    case _:
        print ("Dígito errado!")

print (biblioteca)

# Permitir excluir um livro do dicionário.
excluir_obra = int(input("Digite a obra que deseja excluir\n" "1- Use a Cabeça Java \n" "2 - O Pequeno Príncipe\n""3 -A Culpa é das Estrelas\n""4 - 1984\n""5 - Extraordinário\n""Sua escolha: "))

match excluir_obra:
    case 1:
        del biblioteca["Use a Cabeça Java"]
    case 2:
        del biblioteca["O Pequeno Príncipe"]
    case 3:
        del biblioteca["A Culpa é das Estrelas"]
    case 4:
        del biblioteca["1984"]
    case 5:
        del biblioteca["Extraordinário"]
    case _:
        print ("Dígito errado!")

print (list(biblioteca.keys()))

# Exibir a quantidade total de livros cadastrados.

print (len(biblioteca))