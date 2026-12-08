aluno = {
    "nome" : "Antonio",
    "idade": 25,
    "curso": "Programação"
}

print (aluno ['nome'], aluno ['curso'])

aluno ["curso"] = "Programação em Python" #dicionário é mutável
aluno ["ativo"] = True #e iterável

print (aluno)

for nome, curso in aluno.items():
    print (nome, curso)

aluno.update({'bairro':'Centro', 'UF':'RJ'})
print (aluno)

print(aluno.values()) #imprime só os valores
print(aluno.items()) #imprime os itens, ordenado por colunas