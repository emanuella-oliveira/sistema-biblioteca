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

        cursor.execute("SELECT VERSION()")
        versao = cursor.fetchone()
        print("Versão do MySQL:", versao[0])

except Error as e:
    print(" Erro ao conectar ou executar comandos:", e)

finally:
    if 'conexao' in locals() and conexao.is_connected():
        cursor.close()
        conexao.close()
        print(" Conexão encerrada.")
