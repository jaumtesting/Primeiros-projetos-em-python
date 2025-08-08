/*
public = classe acessivel para outras classes. static é o metodo ou função que ira utilizar.
o int antes do calc é o tipo de info que ira ser passada para a função calc. calc é o nome dado a função
*/

public class OpAritmetico { //classe mãe publica 
    public static int calc(int a, int b) {/*  os valores a, b dentro dos parenteses 
        são as variaveis que serão substituidas pelos paramentros que serão passados a função calc. o int antes de a, b reafimar o tipo de informação passada. 
         */
        
        
        return a - b; // o return é o procedimento feito com os paramentros passados para função calc
    }
    public static void main(String [] args) {
        /*o resul é uma variavel criada para armazenar o que a função calc faz, os valores estão definidos logo em seguida separados por virgula. 
         * o int é tipo de variavel que o resul é. 
         */
         
         
         
         /* Estamos importando a classe de uma outra aba, para utilizar a função calc feita nela*/
         
        soma s = new soma(); /* estou pegando do arquivo soma.java aberto em outra aba do gdb e trazendo a classe para atual. O return da função presente
        na classe da aba soma é * a + b* */
        
        /*explicação do código: "soma" é o arquivo que possui a função calc que quero dele
        
        "s" é uma variavel que vai receber o conteúdo da classe da aba soma
        
        "soma s = new " aqui o codigo está dizendo que vai ajustar a variavel "s" criada, 
        para ser a (nova(new)(igual))) ao conteudo da classe da aba "Soma". 
        e fazemos isso usando o :
        new soma()
        
        */
        
        /*Aqui estamos puxando a função calc da variavel s(aquela que virou a classe da aba soma após o procedimento feito a cima 
        . (relembrando: ' soma s = new soma();  ) */
        int resul = s.calc (2, 5); 
        /*ao utilizar  = s.calc(2,5)
        estamos dizendo ao programa:  result  é igual a = puxe do conteúdo de (s).especificamente a função calc e passe os parametros (2,5); para ela*/
        /* a variavel resut será igual ao resultado do procedimento feito pela função
        logo resul= 7 */
        
        
        
        
        /*          estou passando o valores para a função usando o nome dela * calc * em seguida dentro dos parenteses estão os valores que eu atribui
         * para *a, b* dentro da função calc 
         *   codigo bruto: int resul = calc (2, 5);
         * lembre-se o vscode associa as variaveis automaticamente.    */
        System.out.println("O resultado é: " + resul); 
    }
}
