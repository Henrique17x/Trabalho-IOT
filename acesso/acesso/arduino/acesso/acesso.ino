#include <SPI.h>
#include <MFRC522.h>

const int LED = 7;        // LED que representa a porta.
const int PINO_SS = 10;   // Pino SDA (SS) do RC522.
const int PINO_RST = 9;   // Pino RST do RC522.

MFRC522 leitor(PINO_SS, PINO_RST);

void setup() {
  pinMode(LED, OUTPUT);
  digitalWrite(LED, LOW);   // Começa com a porta fechada.

  Serial.begin(9600);
  SPI.begin();
  leitor.PCD_Init();
}

void loop() {
  // 1) Verifica se o Python mandou alguma resposta.
  if (Serial.available() > 0) {
    char comando = Serial.read();

    if (comando == '1') {
      digitalWrite(LED, HIGH);  // Acesso liberado.
      delay(2000);              // Fica aceso por 2 segundos.
      digitalWrite(LED, LOW);
    }
    if (comando == '0') {
      digitalWrite(LED, LOW);   // Acesso negado.
    }
  }

  // 2) Se não tem cartão novo, volta ao início do loop.
  if (!leitor.PICC_IsNewCardPresent()) {
    return;
  }
  if (!leitor.PICC_ReadCardSerial()) {
    return;
  }

  // 3) Envia o UID para o Python. Exemplo: UID:040A10F2
  Serial.print("UID:");
  for (int i = 0; i < leitor.uid.size; i++) {
    if (leitor.uid.uidByte[i] < 16) {
      Serial.print("0");  // Mantém sempre dois dígitos.
    }
    Serial.print(leitor.uid.uidByte[i], HEX);
  }
  Serial.println();

  leitor.PICC_HaltA();  // Termina esta leitura.
}
