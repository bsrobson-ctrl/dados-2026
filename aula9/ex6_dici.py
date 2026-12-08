#dicionários aninhados:
usuarios = {
    "usuario_01":{
        "nome":"Carlos",
        "contato":{"email": "ca@caf.com", "cidade":"Petro"},
        "notas": [9.5, 5.0, 6.6],
    },
    "usuario_02":{
        "nome":"Ana",
        "contato":{"email": "ana@caf.com", "cidade":"Rio de Janeiro"},
        "notas": [8.0, 7.5, 9.0],
    }
}

#imprimindo uma informação num dicionário aninhado
print(usuarios["usuario_02"]["contato"]["email"])

#adicionando itens
usuarios["usuario_01"]["notas"].append(8.0)
print(usuarios["usuario_01"])