horas = float(input("Digite o número de horas trabalhadas no ano: "))
extras = float(input("Digite no número de horas extras: "))
total_horas = horas * 10
total_extras = extras * 15
total = total_horas + total_extras

print (f"Seu salário anual é de: R${total:.2f}")