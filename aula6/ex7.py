frutas = ["laranja", "abacate", "morango", "ameixa"]

#adicionar itens a listas:
frutas = frutas + ["carambola"] #inserir concatenando

frutas.append("tangerina") #insere no final da lista
frutas.insert(0,"banana") #insere no início da lista

frutas.append(input("Digite uma fruta: "))
frutas.pop() #para remover itens, padrão é o último
frutas.remove() #remove item específico, precisa passar o nome do item
print (frutas)