import os
import json
lista_arquivos = os.listdir('\\curso')
print(lista_arquivos)
texto = '{"nome": "Bruno", "curso": "programação"}'
aluno = json.loads(texto)
print(aluno)