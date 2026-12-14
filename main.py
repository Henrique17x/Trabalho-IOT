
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
    +++++++++++++++++++++++++++++++++++++++++++++++


#include <SPI.h>
#include <MFRC522.h>

#define PINO_SS 10
#define PINO_RST 9
#define PINO_LED 7

MFRC522 rfid(PINO_SS, PINO_RST);

bool ledLigado = false;
unsigned long inicioLiberacao = 0;

void setup() {
  Serial.begin(9600);

  SPI.begin();
  rfid.PCD_Init();

  pinMode(PINO_LED, OUTPUT);
  digitalWrite(PINO_LED, LOW);
}

void loop() {

  if (Serial.available() > 0) {
    char comando = Serial.read();

    if (comando == '1') {
      digitalWrite(PINO_LED, HIGH);
      ledLigado = true;
      inicioLiberacao = millis();
    }
    else if (comando == '0') {
      digitalWrite(PINO_LED, LOW);
      ledLigado = false;
    }
  }

  if (ledLigado && millis() - inicioLiberacao >= 2000) {
    digitalWrite(PINO_LED, LOW);
    ledLigado = false;
  }

  if (!rfid.PICC_IsNewCardPresent() ||
      !rfid.PICC_ReadCardSerial()) {
    return;
  }

  String uid = "";

  for (byte i = 0; i < rfid.uid.size; i++) {
    if (rfid.uid.uidByte[i] < 0x10) {
      uid += "0";
    }

    uid += String(rfid.uid.uidByte[i], HEX);
  }

  uid.toUpperCase();

  Serial.print("UID:");
  Serial.println(uid);

  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();

  delay(1000);
}
