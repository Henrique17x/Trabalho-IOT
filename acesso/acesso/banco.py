# Biblioteca que permite ao Python acessar o MySQL.
import mysql.connector

HOST = "paparella.com.br"
USUARIO = "paparell_aluno_1"
BANCO = "paparell_iot"


def uid_cadastrado(senha, uid):
    # Abre a conexão com o banco de dados.
    conexao = mysql.connector.connect(
        host=HOST,
        user=USUARIO,
        password=senha,
        database=BANCO,
    )
    cursor = conexao.cursor()

    # Procura o UID na tabela. O %s é preenchido com o valor de uid.
    cursor.execute("SELECT uid FROM rfid_credenciais WHERE uid = %s", (uid,))
    resultado = cursor.fetchone()  # None se não encontrar

    cursor.close()
    conexao.close()

    # Se encontrou alguma linha, o UID está cadastrado.
    if resultado is None:
        return False
    else:
        return True
