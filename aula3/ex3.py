nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2)/2

print(f"Média: {media:.1f}")

if media >= 9:
    print ("Aprovado com mérito")
elif media >=7:
    print("Aprovado")
elif media >= 5:
    print ("Recuperação")
else:
    print ("Reprovado")

# aprovado_com_mérito = media >=9
# aprovado = media >= 7
# recuperacao = media >=5
# reprovado = media <5

# match media:
#     case aprovado_com_mérito:
#         print ("Aprovado com mérito")
#     case aprovado:
#         print ("Aprovado")
#     case recuperacao:
#         print ("Recuperação")
#     case reprovado:
#         print ("Reprovado")