import random

num_secreto = random.randint(1,100)
tentativas = 0

print ("Tente acertar o número!")

while True:
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == num_secreto:
        print(f"Você acertou o número! {num_secreto} em {tentativas} tentativas")
        break
    elif palpite < num_secreto:
        print ("Errado! o número deve ser maior")
    else:
        print ("Errado! o número deve ser menor")