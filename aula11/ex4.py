a= {1,2,3,4}
b = {3,4,5,6}

print (a|b) #usando pipe, une duas listas, excluindo duplicidades
print(a.union(b)) #comando pipe, faz a mesma coisa do pipe
print (a-b) #imprime o que tem no 'a', excluindo o conteúdo de 'b'
print (a.difference(b)) #mesma coisa do exemplo acima
print(a&b) # imprime os elementos em comum
print (a.intersection(b))#mesma coisa do exemplo acima
print(a^b) #mosta apenas o elementos que aparecem uma vez
print(a.symmetric_difference(b)) #mesma coisa do exemplo acima
