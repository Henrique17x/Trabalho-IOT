
import serial
import time
from getpass import getpass
import mysql.connector
from banco import Banco

# Configurações
PORTA = "COM5"
VELOCIDADE = 9600

def principal():
    banco = Banco(getpass("Senha do MySQL: "))

    try:
        with serial.Serial(PORTA, VELOCIDADE, timeout=1) as arduino:
            time.sleep(2)

            print("Sistema de acesso RFID iniciado!")
            print("Aproxime um cartão ou uma tag.")
            print("Pressione Ctrl+C para encerrar.\n")

            while True:
                linha = arduino.readline().decode(
                    "utf-8", errors="ignore"
                ).strip()

                if not linha.startswith("UID:"):
                    continue

                uid = linha[4:].upper()

                # Valida o formato do UID
                if len(uid) not in (8, 14, 20) or any(
                    c not in "0123456789ABCDEF" for c in uid
                ):
                    continue

                print(f"UID identificado: {uid}")

                try:
                    permitido = banco.acesso_permitido(uid)

                    if permitido:
                        arduino.write(b"1")
                        print("Acesso liberado!\n")
                    else:
                        arduino.write(b"0")
                        print("Acesso negado!\n")

                except mysql.connector.Error as erro:
                    print(f"Erro ao consultar MySQL: {erro}")
                    arduino.write(b"0")

    except serial.SerialException as erro:
        print(f"Erro na porta {PORTA}: {erro}")

    except KeyboardInterrupt:
        print("\nSistema encerrado.")

if __name__ == "__main__":
    principal()
