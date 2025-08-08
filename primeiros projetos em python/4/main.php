<?php
$x = false;
$receba = 0;

for ($i = 0; $i < 10; $i++) {
    while (!$x) {
        try {
            $geralnumber = readline("Digite um número: ");
            (int)$receba += (int)$geralnumber;
            $x = true;
        } catch (Exception $e) {
            echo("Entrada inválida. Digite apenas números!\n");
        }
    }
    $x = false; // Resetar $x para a próxima iteração
}

echo "A soma dos números é: " . $receba . "\n";
?>
