fun main() {
    var condition = false
    var total2 = 0
    fun clearScreen() {
    repeat(100) { println() } // Imprime 100 linhas em branco para "limpar" o terminal
}
    
    
    while (!condition) {
        try {
        println("""!Olá Seja bem vindo a hamburgueria!
        Por favor Digite o valor correspondente ao lanche desejado ou 4 para encerrara operação
        
        Cardapio        Preços
        
        1- Hotdog          5,00 R$
        2- Pastel          2,00 R$
        3- Pizza           15,00 R$
        4- finalizar operação\n
        """.trimIndent())
        
            println(" digite abaixo ↓ ");val input: Int = readLine()?.toIntOrNull() ?: 0
            val lancheEscolhido = when (input) {
                1 -> 5
                2 -> 2
                3 -> 15
                4 -> 0
                else -> 0
            }
            clearScreen()

            if (lancheEscolhido == 0) {
                condition = true
            } else if (lancheEscolhido < 2 || lancheEscolhido > 4 ) {
                clearScreen()
                println("Lanche inválido, tente novamente!primeira verificação")
            } else {
                total2 += lancheEscolhido
                println("O total atual é: $total2")
                println("Escolha mais um pedido ou encerre a operação: ")
            }
        } catch (e: NumberFormatException) {
            clearScreen()
            println("Ops... comando não reconhecido!")
            condition = true
        }
    }
}
