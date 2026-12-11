def calcular_comissao(lista):
    comissao_qtd_venda = 20*len(lista)
    comissao_percentual = 0.01 * sum(lista)
    return comissao_qtd_venda, comissao_percentual

vendas = [1000, 2000, 3000, 4000, 5000]
print(calcular_comissao(vendas))
comissao_qtd_venda, comissao_percentual = calcular_comissao(lista=vendas)
print(f"Comissão por quantidade de vendas: {comissao_qtd_venda}")
print(f"Comissão por percentual de vendas: {comissao_percentual}")
