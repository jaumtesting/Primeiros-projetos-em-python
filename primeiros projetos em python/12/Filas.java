public class Fila{
    int inicio;
    int fim;
    int tamanho;
    int qtdeElemento;
    int dados[];
    
    
    
    public fila(){
        inicio = fim = -1;
        tamanho = 100;
        dados = new int[tamanho];
        qtdElementos = 0;
    }
    
    
// qtdElementos zerada retorna true
    public boolean estaVazia(){
        if (qtdeElementos == 0){
            return true;
        }
        // qtdElementos acima de zero retorna false
        return false;
    }
    
    
    
    
    public boolean estaCheia(){
        //se a quantidade de qtdeElementos for igual ao tamanho da lista -1
        // significa que a lista está cheia pois ela começa no indicie 0
        
        //por exemplo se um fila possui 99 indicies, na verdade ela possui 100 itens pois a contagem coemça
        //a partir do indicie 0
        //sendo assim lista[0] = iten1;
        //percebe que o indicie 0 possui um  iten atribuido? dessa forma o contador fica como simbólico e 
        //deve ser adaptado a esse sistema da lista
        if (qtdeElementos == tamanho -1){
            return true;
        }
        return false;
    }
    
    
    
    
    public void adicionar (int elemento){
        if (! estaCheia()){
            if(inicio == -1){
                inicio = 0;
            }
            fim++;
            dados[fim] = elementos;
            qtdeElementos++;
        }
    }
    
    public void remover (){
        if(!estaVazia()){
            inicio++;
            qtdeElementos--;
        }
    }
    
    
    public void mostrar(){
        String elementos = " ";
        for(int i = inicio; i<=fim; i++){
            elementos += dados[i] + " - ";
        }
        System.out.println(elementos);
    }
        
    
    
    
    }
    //compareTo metodo de comparação de strings que reconhece o a - z como uma sequencia crescente
}