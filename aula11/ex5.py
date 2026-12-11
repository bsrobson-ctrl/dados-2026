joao = {'Maria', 'Pedro', 'Lucas', 'Julia'}
marina = {'Pedro', 'Julia', 'Amanda', 'Carlos'}

#Quem são os amigos em comum?
print(joao&marina)

#Quem Marina segue e João não?
print(marina - joao)

#Quantas pessoas diferentes são seguidas?
print(f"Pessoas diferentes seguidas: {len(marina | joao)} - {marina | joao}")