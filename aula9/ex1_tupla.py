pessoa = ("João", 30, "Engenheiro", "São Paulo", ("Python", "Java", "C++"))
print (type(pessoa))
print (len(pessoa))
print (pessoa [0], pessoa [1], pessoa [4] [1])

#tuplas são imutáveis!
print (id(pessoa))
pessoa = pessoa + ('joão@da.com',) #feito uma concatenação, é criado uma nova tupla. Se não for mudado o nome da variável, a tupla nova substitui a antiga no código
print (id(pessoa))
print (pessoa)