from tabulate import tabulate
from core.product import encontrar_produto_por_id, baixar_estoque

def iniciar_atendimento(cliente_num, produtos):
    print(f"Iniciando atendimento para Cliente {cliente_num}")
    itens = []
    total_cliente = 0
    while True:
        id_prod = input("Insira o ID do produto (ou 'f' para finalizar): ")
        if id_prod.lower() == 'f':
            break
        try:
            id_prod = int(id_prod)
            prod = encontrar_produto_por_id(produtos, id_prod)
            if prod is None:
                print("Erro: produto não cadastrado")
                continue
            qtd = int(input("Insira a quantidade: "))
            if qtd <= 0:
                print("Erro: quantidade deve ser maior que zero")
                continue
            # Optional: Check stock availability (uncomment to enable)
            # if qtd > prod[2]:
            #     print(f"Erro: estoque insuficiente para {prod[1]} (disponível: {prod[2]})")
            #     continue
            nova_qtd = baixar_estoque(produtos, id_prod, qtd)
            if nova_qtd is None:
                print("Erro: falha ao atualizar estoque")
                continue
            preco_total = calcular_preco_total(prod[3], qtd)
            item = [id_prod, prod[1], qtd, prod[3], preco_total]
            itens.append(item)
            total_cliente += preco_total
        except ValueError:
            print("Erro: entrada inválida")
    return itens, total_cliente

def calcular_preco_total(preco_unit, qtd):
    return preco_unit * qtd

def exibir_nota_fiscal(cliente_num, itens, total):
    headers = ["ID Item", "Nome Produto", "Quantidade", "Preço Unitário", "Preço Total"]
    tabela = []
    for item in itens:
        tabela.append(item)
    print(f"Nota Fiscal - Cliente {cliente_num}")
    print(tabulate(tabela, headers=headers, tablefmt="grid"))
    print(f"Total: {total:.2f}")

def exibir_resumo_vendas(vendas):
    headers = ["Cliente", "Total Compra"]
    tabela = []
    total_vendas = 0
    for venda in vendas:
        tabela.append([f"Cliente {venda[0]}", venda[1]])
        total_vendas += venda[1]
    print("Lista de Clientes Atendidos:")
    print(tabulate(tabela, headers=headers, tablefmt="grid"))
    print(f"Total de Vendas: {total_vendas:.2f}")

def exibir_produtos_sem_estoque(sem_estoque):
    if sem_estoque:
        headers = ["ID", "Nome", "Quantidade", "Preço"]
        print("Produtos sem Estoque:")
        print(tabulate(sem_estoque, headers=headers, tablefmt="grid"))
    else:
        print("Nenhum produto sem estoque.")
        