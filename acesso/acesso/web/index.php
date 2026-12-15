<?php
// Dados de conexão (os mesmos do banco.py).
$host = 'paparella.com.br';
$usuario = 'paparell_aluno_1';
$banco = 'paparell_iot';
$senha = getenv('RFID_DB_PASSWORD');

$mensagem = '';

// Conecta ao MySQL usando PDO.
$pdo = new PDO("mysql:host=$host;dbname=$banco;charset=utf8mb4", $usuario, $senha);

// Se o formulário foi enviado, cadastra a credencial.
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $uid = strtoupper(trim($_POST['uid']));
    $nome = trim($_POST['nome']);

    if ($uid === '' || $nome === '') {
        $mensagem = 'Preencha o UID e o nome.';
    } else {
        // Verifica se o UID já existe.
        $consulta = $pdo->prepare('SELECT uid FROM rfid_credenciais WHERE uid = ?');
        $consulta->execute([$uid]);

        if ($consulta->fetch()) {
            $mensagem = 'Este UID já está cadastrado.';
        } else {
            $inserir = $pdo->prepare('INSERT INTO rfid_credenciais (uid, nome) VALUES (?, ?)');
            $inserir->execute([$uid, $nome]);
            $mensagem = 'Credencial cadastrada.';
        }
    }
}

// Lê todas as credenciais para mostrar na tabela.
$lista = $pdo->query('SELECT uid, nome FROM rfid_credenciais ORDER BY nome')->fetchAll();
?>
<!doctype html>
<html lang="pt-BR">
<head>
    <meta charset="utf-8">
    <title>Acesso RFID</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 2rem; color: #12394f; }
        label { display: block; margin: 0.6rem 0; }
        table { border-collapse: collapse; width: 100%; }
        th, td { text-align: left; padding: 0.5rem; border-bottom: 1px solid #ccc; }
    </style>
</head>
<body>
    <h1>Acesso RFID</h1>

    <h2>Cadastrar cartão ou tag</h2>
    <p><?php echo htmlspecialchars($mensagem); ?></p>

    <form method="post">
        <label>UID <input type="text" name="uid" maxlength="20"></label>
        <label>Nome <input type="text" name="nome" maxlength="80"></label>
        <button type="submit">Cadastrar</button>
    </form>

    <h2>Credenciais cadastradas</h2>
    <table>
        <tr><th>UID</th><th>Nome</th></tr>
        <?php foreach ($lista as $linha) { ?>
            <tr>
                <td><?php echo htmlspecialchars($linha['uid']); ?></td>
                <td><?php echo htmlspecialchars($linha['nome']); ?></td>
            </tr>
        <?php } ?>
    </table>
</body>
</html>
