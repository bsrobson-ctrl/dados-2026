#desempacotamento (unpacking)

pessoa = ["Jorge", 18, "Programador", "Java"]
a, *b = pessoa # a imprime "Jorge", *b imprime o resto
*c, d = pessoa # o contrário do exemplo de cima
