paises = ["Brasil", "França", "Alemanha", "Irã", "Chile"]

pais = input("Digite o nome do país: ")

for i in paises:
    if pais.lower() == i.lower():
        print ("País encontrado")
        break
else:
    print ("País não encontrado")