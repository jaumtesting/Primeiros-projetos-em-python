fun main() {
    println("Defina o valor de A: \n")
    var a: String? = readLine()
    if(a !is String){
    try {
        var num: Int = a?.toInt() ?: 0
        a = "A é o número: $num"
    } catch (e: Exception) {
        // Se ocorrer uma exceção, o código dentro deste bloco será executado
        // Aqui você pode lidar com a exceção de forma geral
        println("Ocorreu um erro ao converter o valor de A para Int.")
        // Você pode decidir o que fazer em caso de erro, como sair do loop
        // ou exibir uma mensagem de erro, ou qualquer outra ação apropriada
        return
    }}

    /*O operador (?:) está sendo utilizado para caso a variável A seja nula
    e tenha seu valor repassado para o B, ao invés de B receber o valor de nulo, B receba
    o valor definido após o operador (?:) como padrão, nesse caso "0"*/
    val b: String = a ?: "0"
    println(b + "b É UMA STRING")
}
