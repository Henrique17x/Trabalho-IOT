import time
import serial
from banco import uid_cadastrado

# Troque COM4 pela porta que aparece na Arduino IDE.
PORTA = "COM3"
VELOCIDADE = 9600

senha = input("Senha do MySQL: ")

arduino = serial.Serial(PORTA, VELOCIDADE, timeout=1)
time.sleep(2)  # Espera o Arduino reiniciar.

print("Aproxime um cartão ou uma tag. Pressione Ctrl+C para sair.")

try:
    while True:
        # Lê uma linha enviada pelo Arduino e converte para texto.
        linha = arduino.readline().decode("ascii", errors="ignore").strip()

        # Só continua se a linha começar com "UID:".
        if linha.startswith("UID:"):
            uid = linha[4:]  # Pega o texto depois de "UID:".
            print("UID lido:", uid)

            try:
                permitido = uid_cadastrado(senha, uid)
            except Exception as erro:
                print("Falha na consulta ao MySQL:", erro)
                permitido = False

            if permitido:
                arduino.write(b"1")
                print("Acesso liberado.")
            else:
                arduino.write(b"0")
                print("Acesso negado.")

except KeyboardInterrupt:
    print("Programa encerrado.")

arduino.close()
