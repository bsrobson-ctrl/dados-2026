# inicializar matriz 10x12 >>>>

assentos = [[0 for j in range(12)] for i in range(10)]

reservados = 0
nao_reservados = 120
preco = 25.00

# Exibição inicial da sala

print("===== SISTEMA DE RESERVA DE CINEMA ======")
print("\nMapa inicial de assentos:")

print("\n===== MAPA DE ASSENTOS =====")

for i in range(10):

    for j in range(12):

        print(assentos[i][j], end=" ")

    print()

# Reservas 

while True:

    print("\nDigite a linha e a coluna do assento desejado.")
    print("Digite 0 para encerrar.")

    linha = int(input("Linha: "))

    # Verificar se o usuario quer encerrar a operação

    if linha == 0: 

        break

    coluna = int(input("Coluna: "))

    if coluna == 0:

        break

    # Verificar se a posição existe

    if linha < 1 or linha > 10 or coluna < 1 or coluna > 12:

        print("\nAssento inexistente!")

    # Verificar se o assento já está reservado

    elif assentos[linha - 1][coluna -1] == 1:

        print("\nAssento já está reservado!")

    # Realizar reserva

    else: 

        assentos[linha - 1][coluna -1] = 1

        reservados += 1
        nao_reservados -= 1

        print("\nAssento reservado com sucesso!")


    # Exibindo todos os assentos após cada tentativa
    
    print("\n===== MAPA DE ASSENTOS =====")

    for i in range(10):

        for j in range(12):

            print(assentos[i][j], end=" ")

        print()

# Calculos

percentual_reservados = (reservados / 120) * 100
percentual_nao_reservados = (nao_reservados / 120) * 100

arrecadacao = reservados * preco

# Relatorio final 

print("\n===== RELATORIO FINAL =====")

print(f"\nQuantidade de assentos reservados: {reservados}")
print(f"Percentual de assentos reservados: {percentual_reservados:.2f}%")

print(f"\nQuantidade de assentos não reservados: {nao_reservados}")
print(f"Percentual de assentos não reservados: {percentual_nao_reservados:.2f}%")

print(f"\nTotal geral arrecadado: R$ {arrecadacao:.2f}")

print("\nPrograma encerrado!")