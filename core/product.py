from data.db import atualizar_estoque

def encontrar_produto_por_id(produtos, id_prod):
    for prod in produtos:
        if prod[0] == id_prod:
            return prod
    return None

def baixar_estoque(produtos, id_prod, qtd):
    for prod in produtos:
        if prod[0] == id_prod:
            prod[2] -= qtd
            atualizar_estoque(id_prod, qtd)  # Atualiza no DB também
            return prod[2]
    return None

def produtos_sem_estoque(produtos):
    sem_estoque = []
    for prod in produtos:
        if prod[2] == 0:
            sem_estoque.append(prod)
    return sem_estoque