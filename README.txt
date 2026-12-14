PROJETO: CONTROLE DE ACESSO RFID

ARQUIVOS
- banco.py: conecta ao MySQL e consulta se o UID existe.
- main.py: recebe o UID pela serial, consulta o banco e envia 1 ou 0 ao Arduino.
- arduino/acesso/acesso.ino: lê o cartão/tag e controla o LED.
- web/index.php: site para cadastrar e listar credenciais.

1) PREPARAR O PYTHON
Abra o Prompt de Comando na pasta principal do projeto e execute:
py -m venv venv\acesso
venv\acesso\Scripts\activate.bat
python -m pip install pyserial mysql-connector-python

2) PREPARAR O MYSQL
Conecte-se ao banco de dados da aula:
mysql -h paparella.com.br -u paparell_aluno_1 -p paparell_iot

Execute:
CREATE TABLE IF NOT EXISTS rfid_credenciais (
    uid VARCHAR(20) CHARACTER SET ascii COLLATE ascii_bin PRIMARY KEY,
    nome VARCHAR(80) NOT NULL
);

3) PREPARAR O ARDUINO
Na Arduino IDE, instale a biblioteca MFRC522.
Abra arduino/acesso/acesso.ino, selecione Arduino Uno e a porta correta e carregue o programa.
Ligue o RC522 conforme o PDF:
RC522 3.3V -> Uno 3.3V
RC522 GND  -> Uno GND
RC522 SDA  -> Uno D10
RC522 SCK  -> Uno D13
RC522 MOSI -> Uno D11
RC522 MISO -> Uno D12
RC522 RST  -> Uno D9
RC522 IRQ  -> sem ligacao
LED: Uno D7 -> resistor 220 a 330 ohms -> perna longa do LED;
perna curta do LED -> GND.
Use conversor de nivel logico adequado entre sinais de 5V do Uno e 3,3V do RC522, conforme o PDF.
Nao alimente o RC522 com 5V.

4) EXECUTAR O PYTHON
Confira a porta COM no menu Ferramentas > Porta da Arduino IDE.
Edite PORTA = "COM4" em main.py se necessario.
Feche o Monitor Serial da Arduino IDE.
No terminal com ambiente virtual ativo, execute:
python main.py
Digite a senha do MySQL quando solicitada.
Aproxime o cartao/tag. O UID sera mostrado no terminal.

5) EXECUTAR O SITE (PHP 8 + pdo_mysql)
Abra OUTRO Prompt de Comando na pasta principal.
Digite:
set /p "RFID_DB_PASSWORD=Senha do MySQL: "
php -S 127.0.0.1:8000 -t web
Abra no navegador:
http://127.0.0.1:8000/index.php

Se o PHP do XAMPP nao estiver no PATH, use:
"C:\xampp\php\php.exe" -S 127.0.0.1:8000 -t web

No primeiro terminal, mantenha python main.py em execucao.
No site, informe o UID lido no terminal e um nome. Depois aproxime a credencial novamente.
UID cadastrado: o Python libera e o LED acende por 2 segundos.
UID nao cadastrado: o Python nega e o LED permanece apagado.

IMPORTANTE
- A senha do MySQL nao esta gravada nos arquivos.
- A tabela deve existir no banco da aula e a conta precisa ter permissao para consultar/inserir.
- O site e o Python usam a mesma tabela rfid_credenciais.
- O site e o Python precisam acessar o mesmo banco da aula.
- Nao invente UID: leia o cartao/tag real na escola.
- Feche o Monitor Serial antes de iniciar main.py, pois apenas um programa pode usar a porta serial por vez.
