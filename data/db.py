import mysql.connector

def conectar_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="supermercado_db"
    )

def criar_tabelas():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            id INT PRIMARY KEY,
            nome VARCHAR(255),
            quantidade INT,
            preco FLOAT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vendas (
            id INT AUTO_INCREMENT PRIMARY KEY,
            cliente_num INT,
            total FLOAT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS itens_venda (
            id INT AUTO_INCREMENT PRIMARY KEY,
            venda_id INT,
            produto_id INT,
            quantidade INT,
            preco_unitario FLOAT,
            preco_total FLOAT
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

def inserir_produtos_iniciais():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM produtos")
    count = cursor.fetchone()[0]
    if count == 0:
        produtos_iniciais = [
            [1, "Produto 1", 1, 10.0],
            [2, "Produto 2", 2, 20.0],
            [3, "Produto 3", 3, 30.0],
            [4, "Produto 4", 4, 40.0],
            [5, "Produto 5", 5, 50.0]
        ]
        for prod in produtos_iniciais:
            cursor.execute("INSERT INTO produtos (id, nome, quantidade, preco) VALUES (%s, %s, %s, %s)", prod)
        conn.commit()
    cursor.close()
    conn.close()

def ler_produtos():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome, quantidade, preco FROM produtos")
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return [list(p) for p in produtos]

def atualizar_produto(produto):
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE produtos SET quantidade = %s WHERE id = %s", (produto[2], produto[0]))
    conn.commit()
    cursor.close()
    conn.close()

def salvar_venda(cliente_num, total, itens):
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO vendas (cliente_num, total) VALUES (%s, %s)", (cliente_num, total))
    venda_id = cursor.lastrowid
    for item in itens:
        cursor.execute("INSERT INTO itens_venda (venda_id, produto_id, quantidade, preco_unitario, preco_total) VALUES (%s, %s, %s, %s, %s)",
                       (venda_id, item[0], item[2], item[3], item[4]))
    conn.commit()
    cursor.close()
    conn.close()

def ler_vendas():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT cliente_num, total FROM vendas ORDER BY cliente_num")
    vendas = cursor.fetchall()
    cursor.close()
    conn.close()
    return [list(v) for v in vendas]

def atualizar_estoque(produto_id, quantidade_comprada):
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT quantidade FROM produtos WHERE id = %s FOR UPDATE", (produto_id,))
    qtd_atual = cursor.fetchone()[0]
    nova_qtd = qtd_atual - quantidade_comprada
    cursor.execute("UPDATE produtos SET quantidade = %s WHERE id = %s", (nova_qtd, produto_id))
    conn.commit()
    cursor.close()
    conn.close()
    return nova_qtd
