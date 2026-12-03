# senha = ""
# tentativa = 0

# while senha != "123":
#     senha = input("Digite a senha: ")
#     tentativa = tentativa + 1
#     print("Tente Novamente")
#     if tentativa ==3 :
#         print ("Acesso negado")
#         break
#     # else:
#     #     print ("Acesso permitido")
# else:
#     print ("Acesso permitido")

senha_correta="123"
tentativa=0

while tentativa < 3:
    senha = input("Digite a senha:")
    
    if senha == senha_correta:
        print("Acesso permitido!")
        break
    else:
        tentativa = tentativa + 1
        print(f"Senha incorreta! \nTentativas restantes: {3-tentativa}")
        if tentativa == 2:
                    print ("Atenção! Essa é a sua última tentativa")
else:
    print("Usuário bloqueado")