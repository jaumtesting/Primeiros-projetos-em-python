fun main() {
    var condition = false
    var total2 = 0
    var unidades = 0
    fun clearScreen() {
     print("\u001b[H\u001b[2J") // Sequência de escape ANSI para limpar o terminal
    System.out.flush()}
    
    
    while (!condition) {
        try {
        println("""!Olá Seja bem vindo a hamburgueria!
        Por favor, Digite o valor correspondente ao lanche desejado ou 4 para encerrar a operação
        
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
            if (lancheEscolhido == 0) {
                clearScreen()
                condition = true
                println("finalizado!\nO seu total é de: $total2")}
            else{clearScreen()
            println("Quantas unidades desse mesmo lanche você deseja? Digite abaixo ↓")
            unidades = readLine()?.toIntOrNull()?: 0}
            while(unidades < 0){
                clearScreen()
                println("É necessário informar ao menos uma unidade")
                println("Informe a quantidade abaixo ↓")
                unidades = readLine()?.toIntOrNull()?: 0
            }
            
            clearScreen()

            if (lancheEscolhido == 0) {
                clearScreen()
                condition = true
                println("finalizado!\nO seu total é de: $total2")
            } else if (input < 1 || input > 5 ) {
                clearScreen()
                println("Lanche inválido, tente novamente!primeira verificação")
            } else {
            
            if (lancheEscolhido == 5) {
        println("\nVocê está adquirindo $unidades unidades do lanche hotdog")
        
    } else if (lancheEscolhido == 2) {
        println("\nVocê está adquirindo $unidades unidades do lanche pastel")
        println("Escolha mais um pedido ou encerre a operação: ")
    } else {
        println("\nVocê está adquirindo $unidades unidades do lanche pizza")
        println("Escolha mais um pedido ou encerre a operação: ")
    }}
    
    total2 += lancheEscolhido * unidades
    println("O total atual é: $total2 \n\n")

        } catch (e: NumberFormatException) {
            clearScreen()
            println("Ops... comando não reconhecido!")
        }
    }
}

