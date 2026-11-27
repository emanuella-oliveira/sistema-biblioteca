import mysql.connector
from mysql.connector import Error

def conectar():
    return mysql.connector.connect(
        host='localhost',
        database='biblioteca',
        user='root',
        password=''
    )

try:
    conexao = conectar()
    if conexao.is_connected():
        print(" Conectado ao MySQL!")
        cursor = conexao.cursor()

        # =============================================
        # INSERIR NOVO LIVRO
        # =============================================
        sql_inserir = """
            INSERT INTO livro (titulo, isbn, ano_publicacao, quantidade, autor_id, categoria_id, editora_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        valores = ('O Pequeno Príncipe', '978-85-01-07228-5', 1943, 4, None, 1, 1)
        cursor.execute(sql_inserir, valores)
        conexao.commit()
        print(f"📖 Livro inserido! Linhas afetadas: {cursor.rowcount}")

        # =============================================
        # CONSULTAR LIVROS DISPONÍVEIS (usando VIEW)
        # =============================================
        print("\n📚 Livros Disponíveis:")
        print("-" * 60)
        cursor.execute("SELECT * FROM vw_livros_disponiveis")
        resultados = cursor.fetchall()
        for id, titulo, autor, categoria, qtd in resultados:
            print(f"ID: {id} | {titulo} — {autor} | {categoria} | Disponível: {qtd} un.")
        print("-" * 60)

        # =============================================
        # CADASTRAR USUÁRIO (usando PROCEDIMENTO)
        # =============================================
        cursor.callproc('sp_cadastrar_usuario',
                       ('Lucas Almeida', '456.789.123-01', '(98) 98888-9999', 'Centro, São Luís/MA'))
        conexao.commit()
        print(" Usuário cadastrado via Procedimento Armazenado!")

        # =============================================
        # EXECUTAR FUNÇÃO — Total de empréstimos
        # =============================================
        cursor.execute("SELECT fn_total_emprestimos_usuario(1) AS total")
        total = cursor.fetchone()
        print(f" Total de empréstimos do usuário 1: {total[0]}")

except Error as e:
    print(" Erro ao conectar ou executar comandos:", e)

finally:
    if 'conexao' in locals() and conexao.is_connected():
        cursor.close()
        conexao.close()
        print("\n Conexão encerrada.")
