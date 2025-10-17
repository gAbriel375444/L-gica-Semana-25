#estoque de produtos
estoque = [20, 15, 10, 30, 5]

#função pra calcular as vendas
#retirar é o número de produtos vendidos
def vender(estoque, produto, quant):
    if (estoque[produto-1] >= quant):
        estoque[produto-1] -= quant
    else:
        print("Estoque insuficiente")

#função pra calcular o reestoque
#add -> adicionar
#produto -1 -> elemento menos 1 -> indice
def reestocar(estoque, produto, quant):
    estoque[produto-1] += quant

def exibir_estoque(estoque):
    for i, qtd in enumerate(estoque, start= 1):
        print(f"Produto {i}: {qtd} unidades.")

vender(estoque, 1, 3)
vender(estoque, 4, 2)
reestocar(estoque, 5, 10)
exibir_estoque(estoque)