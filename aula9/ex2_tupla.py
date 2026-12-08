times = ("Corinthians", "São Paulo", "Palmeiras", "Santos")

print (sorted(times)) #imprime em ordem ascendente, "sorted A-Z"
print (sorted(times, reverse=True)) #imprime em ordem decrescente, "Z-A"
print (tuple(reversed(times))) #imprime do último da lista ao primeiro

times2 = (
    (1, "Flamengo"),
    (2, "Palmeiras"),
    (3, "Corinthians"),
    (4, "São Paulo"),
    (5, "Santos")
)

print (sorted(times2, key=lambda times:times[1], reverse=True)) #imprime em ordem decrescente pelo nome, não pelo número.
# O parâmetro key é usado para especificar uma função que será aplicada a cada elemento da tupla para determinar a ordem de classificação.
# Neste caso, a função lambda retorna o segundo elemento de cada tupla (o nome do time), e o parâmetro reverse=True indica que a ordenação deve ser feita em ordem decrescente.