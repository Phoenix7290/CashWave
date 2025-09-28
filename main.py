from data.db import criar_tabelas, inserir_produtos_iniciais, ler_produtos, salvar_venda, ler_vendas
from core.product import encontrar_produto_por_id, baixar_estoque, produtos_sem_estoque
from core.cashier import iniciar_atendimento, calcular_preco_total, exibir_nota_fiscal, exibir_resumo_vendas, exibir_produtos_sem_estoque

def main():
    criar_tabelas()
    inserir_produtos_iniciais()
    produtos = ler_produtos()
    cliente_num = 1
    vendas = []

    print("Abrindo o caixa...")
    while True:
        opcao = input("Digite 'i' para Iniciar atendimento ou 'f' para Fechar caixa: ").lower()
        if opcao == 'f':
            break
        if opcao != 'i':
            continue

        itens, total_cliente = iniciar_atendimento(cliente_num, produtos)
        if itens:
            exibir_nota_fiscal(cliente_num, itens, total_cliente)
            salvar_venda(cliente_num, total_cliente, itens)
            vendas.append([cliente_num, total_cliente])
            cliente_num += 1
            produtos = ler_produtos()  # Refresh product list to reflect stock changes

    print("Fechando o caixa...")
    vendas_db = ler_vendas()
    exibir_resumo_vendas(vendas_db)
    sem_estoque = produtos_sem_estoque(ler_produtos())
    exibir_produtos_sem_estoque(sem_estoque)

    print("\nProblema com múltiplos caixas: Race conditions no estoque, onde dois caixas podem ler a mesma quantidade e subtrair simultaneamente, levando a estoque negativo ou inconsistente.")
    print("Solução possível: Usar transações do MySQL com SELECT FOR UPDATE para lockar a linha do produto durante a atualização, garantindo atomicidade.")

if __name__ == "__main__":
    main()