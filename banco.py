
import mysql.connector

HOST = "paparella.com.br"
USUARIO = "paparell_aluno_1"
BANCO = "paparell_iot"

class Banco:
    def __init__(self, senha):
        self.senha = senha

    def conectar(self):
        return mysql.connector.connect(
            host=HOST,
            user=USUARIO,
            password=self.senha,
            database=BANCO,
            connection_timeout=5
        )

    def acesso_permitido(self, uid):
        with self.conectar() as conexao:
            with conexao.cursor() as cursor:
                consulta = """
                    SELECT uid
                    FROM rfid_credenciais
                    WHERE uid = %s
                """

                cursor.execute(consulta, (uid,))
                credencial = cursor.fetchone()

                return credencial is not None
