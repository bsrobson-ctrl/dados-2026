hora = int(input("Digite a hora (0 a 23): "))

if hora >=8 and hora <=12:
    print ("Horário comercial")
elif hora == 13 or hora == 14:
    print ("Horário de almoço")