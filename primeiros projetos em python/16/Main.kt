import java.lang.NumberFormatException

fun main() {
    var condition = false
    var total2 = 0
    println(
        """ 
        !Olá Seja bem vindo a hamburgueria!

        Cardápio        Preços

        1- Hotdog          5,00 R$
        2- Pastel          2,00 R$
        3- Pizza           15,00 R$
        4- Finalizar operação

        Por favor Digite o valor correspondente ao lanche desejado:
        """
    )
    while (!condition) {
        try {
            val input: Int = readLine()?.toInt() ?: 0
            val lancheEscolhido = when (input) {
                1 -> 5
                2 -> 2
                3 -> 15
                4 -> 0
                else -> 0
            }

            if (lancheEscolhido == 0) {
                condition = true
            } else if (lancheEscolhido < 1) {
                println("Lanche inválido, tente novamente!")
            } else {
                total2 += lancheEscolhido
                println("O total atual é: $total2")
                println("Escolha mais um pedido ou encerre a operação: ")
            }

        } catch (e: NumberFormatException) {
            println("Ops... comando não reconhecido. Inicie o programa novamente!")
            condition = true
        }
    }
}
