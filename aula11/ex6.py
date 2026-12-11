estoque = {'Notebook', 'Mouse', 'Teclado', 'Monitor'}
pedido = {'Mouse', 'Monitor', 'Impressora'}

#quais são os produtos disponíveis no pedido:
print (pedido&estoque)

#quais os indisponíveis:
print (pedido - estoque)