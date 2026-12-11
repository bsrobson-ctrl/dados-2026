def calcular_comissao(lista):
    comissao_qtd_venda = 20*len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return comissao_qtd_venda, comissao_percentual

vendas={
    "Vendedor 1": [1000, 2000, 3000],
    "Vendedor 2": [1500, 2500, 3500],
    "Vendedor 3": [2000, 3000, 4000],
    "Vendedor 4": [2500, 3500, 4500],
}

for vendedor in vendas:
    comissao1, comissao2 = calcular_comissao(vendas[vendedor])
    print (f"Vendedor: {vendedor}")
    print (f"Comissão por quantidade: {comissao1:.2f}")
    print (f"Comissão por percentual: {comissao2:.2f}")