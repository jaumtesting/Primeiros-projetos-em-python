#Novo projeto - 15/05/2023
from time import sleep
import os
import statistics
import numpy as np

yellow = '\033[33m'
deffault= '\033[0m'



print(f"{yellow}By: João Eduardo de Jesus Oliveira\n RA:2920482221001 / ADS- 2ºSEMESTRE 2023 \n{deffault}")
print("olá, seja bem vindo!")
sleep(1)
print("...")
sleep(1)
os.system('clear')


print(15*' ',"Medidas de tendencia central e dispersão")

print("\nINFORME A QUANTIDADE DE CADA COR DE UNIFORME QUE VOCÊ VAI COMPRAR")
print('''
-CADA NÚMERO REPRESENTA 10 UNIDADES DE DETERMINADA COR DE UNIFORME.
REPITA OS NUMEROS EM SEQUENCIA PARA ADICIONAR MAIS 10 UNIDADES.
EX: 2,2,2,2  = 40 ÚNIDADE DO UNIFORME PRETO

- Se houver apenas uma unidade de cada cor, o número maior referente a uma das cores escolhidas
será dado como principal.
     
 
 
 
 
 
 
 
 
 
 
 Leia as instruções acima (role o scroll do mouse)
 
     AZUL   (1)  |VERDE (4)  |BRANCO  (7) |ROXO    (9)
     PRETO  (2)  |ROSA  (5)  |LARANJA (8) |AMARELO (10)
     MARROM (3)  |CINZA (6)  |
     
     \n\n
''')

validation = False
while not validation:
    try:
        entrada = input("Digite os números em sequência separados por vírgula:\nDigite aqui: ")
        Log = int(len(entrada))
        if Log == 1:
            raise ValueError("Este é um erro forçado.")
        dados = [int(valor.strip()) for valor in entrada.split(",")]
        for z in dados:
            if z > 10 or z < 1:
                raise ValueError("Este é um erro forçado.")
        for x in dados:
            if not x == int(x):
                raise ValueError("Este é um erro forçado.")
        validation = True
    except:
        print("Números inválidos!\n Lembre-se de fazer referencia apenas aos números dos uniformes (do 1 ao 10)")
        sleep(1.8)
        os.system('clear')







Uazul = dados.count(1)
Upreto = dados.count(2)
Umarrom = dados.count(3)
Uverde = dados.count(4)
Urosa = dados.count(5)
Ucinza = dados.count(6)
Ubranco = dados.count(7)
Ularanja = dados.count(8)
Uroxo = dados.count(9)
Uamarelo = dados.count(10)

Azul = (f"Unforme Azul:{Uazul*10} Unidades")
Preto = (f"Uniforme Preto:{Upreto*10} Unidades")
Marrom = (f"Uniforme Marrom:{Umarrom*10} Unidades")
Verde = (f"Uniforme Verde:{Uverde*10} Unidades")
Rosa = (f"Uniforme Rosa:{Urosa*10} Unidades")
Cinza = (f"Uniforme Cinza:{Ucinza*10} Unidades")
Branco = (f"Uniforme Branco:{Ubranco*10} Unidades")
Laranja = (f"Uniforme Laranja:{Ularanja*10} Unidades") 
Roxo = (f"Uniforme Roxo:{Uroxo*10} Unidades")
Amarelo = (f"Uniforme Amarelo:{Uamarelo*10} Unidades")

quantidadeUni = []
for i in dados:
    quantidadeUni.append(dados.count(i))
os.system('clear')

def count_repetitions(dados):
    max_count = 0
    for i in dados:
        count = dados.count(i)
        if count > max_count:
            max_count = count
    return max_count

parametro = int(count_repetitions(dados))
for i in dados:
    if dados.count(i) == parametro and i == 1:
        print("A maior quantidade de uniformes comprados é referente à cor Azul:")
        print(Azul)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 2:
        print("A maior quantidade de uniformes comprados é referente à cor Preto:")
        print(Preto)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 3:
        print("A maior quantidade de uniformes comprados é referente à cor Marrom:")
        print(Marrom)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 4:
        print("A maior quantidade de uniformes comprados é referente à cor Verde:")
        print(Verde)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 5:
        print("A maior quantidade de uniformes comprados é referente à cor Rosa:")
        print(Rosa)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 6:
        print("A maior quantidade de uniformes comprados é referente à cor Cinza:")
        print(Cinza)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 7:
        print("A maior quantidade de uniformes comprados é referente à cor Branco:")
        print(Branco)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 8:
        print("A maior quantidade de uniformes comprados é referente à cor Laranja:")
        print(Laranja)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 9:
        print("A maior quantidade de uniformes comprados é referente à cor Roxo:")
        print(Roxo)
        contagem = i 
        break
    elif dados.count(i) == parametro and i == 10:
        print("A maior quantidade de uniformes comprados é referente à cor Amarelo:")
        print(Amarelo)
        contagem = i 
        break
dados.sort()
#print("Dados tratados:", dados)
sleep(4)
print("...")
sleep(1)
os.system('clear')


media = statistics.mean(dados)
mediana = statistics.median(dados)
moda = statistics.mode(dados)
quartis = np.percentile(dados, [25, 50, 75])
os.system('clear')
# Imprimindo os resultados em uma tabela com f-string
print(" "*5,f" {yellow}TABELA{deffault}")
print(f'{"Estatística":<15}{"Valor":<10}')
print(f'{"Média":<15}{media:<10.2f}')
print(f'{"Mediana":<15}{mediana:<10}')
print(f'{"Moda":<15}{moda:<10}')
print(f'{"1º Quartil":<15}{quartis[0]:<10}')
print(f'{"2º Quartil":<15}{quartis[1]:<10}')
print(f'{"3º Quartil":<15}{quartis[2]:<10}')

with open('relatoriox.txt','w') as relatoriox:
    relatoriox.write(f"Foram analisados os {len(dados)} elementos da lista ")
    relatoriox.write(f"\n\nA média é {media}\n A mediana é {mediana}\n E por fim a(as) moda(s) é(são):{moda}.\n")
    relatoriox.write(f"\nO 1º Quartil é igual a {quartis[0]}\n\n O 2º Quartil é igual a {quartis[1]}\n\n O terceiro quartil é igual a {quartis[2]}. ")
    relatoriox.write("\nVisao Geral\n")
    dadosx = list(set(dados))
    for i in dadosx:
        if i == 1:
            relatoriox.write(f"{Uazul}")
        elif i == 2:
            relatoriox.write(f"{Upreto}")
        elif i == 3:
            relatoriox.write(f"{Umarrom}")
        elif i == 4:
            relatoriox.write(f"{Uverde}")
        elif i == 5:
            relatoriox.write(f"{Urosa}")
        elif i == 6:
            relatoriox.write(f"{Ucinza}")
        elif i == 7:
            relatoriox.write(f"{Ubranco}")
        elif i == 8:
            relatoriox.write(f"{Ularanja}")
        elif i == 9:
            relatoriox.write(f"{Uroxo}")
        elif i == 10:
            relatoriox.write(f"{Uamarelo}")
            
    relatoriox.write("\nAnálise final\n")
    total = []
    for xb in dados:
        multi = xb
        total.append(multi)
    relatoriox.write(f"Quantidade de Uniformes comprada no total: {len(total)*10} \n \n")
        #############################################################################################
        
    for i in dados:
        if dados.count(i) == parametro and i == 1:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Azul:\n")
            relatoriox.write(Azul)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 2:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Preto:\n")
            relatoriox.write(Preto)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 3:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Marrom:\n")
            relatoriox.write(Marrom)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 4:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Verde:\n")
            relatoriox.write(Verde)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 5:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Rosa:\n")
            relatoriox.write(Rosa)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 6:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Cinza:\n")
            relatoriox.write(Cinza)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 7:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Branco:\n")
            relatoriox.write(Branco)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 8:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Laranja:\n")
            relatoriox.write(Laranja)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 9:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Roxo:\n")
            relatoriox.write(Roxo)
            contagem = i
            break
        elif dados.count(i) == parametro and i == 10:
            relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Amarelo:\n")
            relatoriox.write(Amarelo)
            contagem = i
            break
    

sleep(2)
print("...")
sleep(1)
print("...")
sleep(2)
os.system('clear')
#########################################################################################################
#########################################################################################################
#########################################################################################################
#########################################################################################################


####################################################################################################################



































































def meucode():
    cond=False
    while not cond:
        try:
            entrada = input("Digite os números em sequência separados por vírgula:\nDigite aqui: ")
            Log = int(len(entrada))
            if Log == 1:
                raise ValueError("Este é um erro forçado.")
            dados = [int(valor.strip()) for valor in entrada.split(",")]
            for z in dados:
                if z > 10 or z < 1:
                    raise ValueError("Este é um erro forçado.")
            for x in dados:
                if not x == int(x):
                    raise ValueError("Este é um erro forçado.")
            cond = True
            
        except:
            print("Números inválidos!\n Lembre-se de fazer referencia apenas aos números dos uniformes (do 1 ao 10)")
            sleep(1.8)
            os.system('clear')
    
    
    
    
    
    
    Uazul = dados.count(1)
    Upreto = dados.count(2)
    Umarrom = dados.count(3)
    Uverde = dados.count(4)
    Urosa = dados.count(5)
    Ucinza = dados.count(6)
    Ubranco = dados.count(7)
    Ularanja = dados.count(8)
    Uroxo = dados.count(9)
    Uamarelo = dados.count(10)
    
    Azul = (f"Unforme Azul:{Uazul*10} Unidades")
    Preto = (f"Uniforme Preto:{Upreto*10} Unidades")
    Marrom = (f"Uniforme Marrom:{Umarrom*10} Unidades")
    Verde = (f"Uniforme Verde:{Uverde*10} Unidades")
    Rosa = (f"Uniforme Rosa:{Urosa*10} Unidades")
    Cinza = (f"Uniforme Cinza:{Ucinza*10} Unidades")
    Branco = (f"Uniforme Branco:{Ubranco*10} Unidades")
    Laranja = (f"Uniforme Laranja:{Ularanja*10} Unidades") 
    Roxo = (f"Uniforme Roxo:{Uroxo*10} Unidades")
    Amarelo = (f"Uniforme Amarelo:{Uamarelo*10} Unidades")
    
    quantidadeUni = []
    for i in dados:
        quantidadeUni.append(dados.count(i))
    os.system('clear')
    
    def count_repetitions(dados):
        max_count = 0
        for i in dados:
            count = dados.count(i)
            if count > max_count:
                max_count = count
        return max_count
    
    parametro = int(count_repetitions(dados))
    for i in dados:
        if dados.count(i) == parametro and i == 1:
            print("A maior quantidade de uniformes comprados é referente à cor Azul:")
            print(Azul)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 2:
            print("A maior quantidade de uniformes comprados é referente à cor Preto:")
            print(Preto)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 3:
            print("A maior quantidade de uniformes comprados é referente à cor Marrom:")
            print(Marrom)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 4:
            print("A maior quantidade de uniformes comprados é referente à cor Verde:")
            print(Verde)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 5:
            print("A maior quantidade de uniformes comprados é referente à cor Rosa:")
            print(Rosa)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 6:
            print("A maior quantidade de uniformes comprados é referente à cor Cinza:")
            print(Cinza)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 7:
            print("A maior quantidade de uniformes comprados é referente à cor Branco:")
            print(Branco)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 8:
            print("A maior quantidade de uniformes comprados é referente à cor Laranja:")
            print(Laranja)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 9:
            print("A maior quantidade de uniformes comprados é referente à cor Roxo:")
            print(Roxo)
            contagem = i 
            break
        elif dados.count(i) == parametro and i == 10:
            print("A maior quantidade de uniformes comprados é referente à cor Amarelo:")
            print(Amarelo)
            contagem = i 
            break
    dados.sort()
    #print("Dados tratados:", dados)
    sleep(4)
    print("...")
    sleep(1)
    os.system('clear')
    
    
    media = statistics.mean(dados)
    mediana = statistics.median(dados)
    moda = statistics.mode(dados)
    quartis = np.percentile(dados, [25, 50, 75])
    os.system('clear')
    # Imprimindo os resultados em uma tabela com f-string
    print(" "*5,f" {yellow}TABELA{deffault}")
    print(f'{"Estatística":<15}{"Valor":<10}')
    print(f'{"Média":<15}{media:<10.2f}')
    print(f'{"Mediana":<15}{mediana:<10}')
    print(f'{"Moda":<15}{moda:<10}')
    print(f'{"1º Quartil":<15}{quartis[0]:<10}')
    print(f'{"2º Quartil":<15}{quartis[1]:<10}')
    print(f'{"3º Quartil":<15}{quartis[2]:<10}')
    
    with open('relatoriox.txt','w') as relatoriox:
        relatoriox.write(f"Foram analisados os {len(dados)} elementos da lista ")
        relatoriox.write(f"\n\nA média é {media}\n A mediana é {mediana}\n E por fim a(as) moda(s) é(são):{moda}.\n")
        relatoriox.write(f"\nO 1º Quartil é igual a {quartis[0]}\n\n O 2º Quartil é igual a {quartis[1]}\n\n O terceiro quartil é igual a {quartis[2]}. ")
        relatoriox.write("\nVisao Geral\n")
        dadosx = list(set(dados))
        for i in dadosx:
            if i == 1:
                relatoriox.write(f"{Uazul}")
            elif i == 2:
                relatoriox.write(f"{Upreto}")
            elif i == 3:
                relatoriox.write(f"{Umarrom}")
            elif i == 4:
                relatoriox.write(f"{Uverde}")
            elif i == 5:
                relatoriox.write(f"{Urosa}")
            elif i == 6:
                relatoriox.write(f"{Ucinza}")
            elif i == 7:
                relatoriox.write(f"{Ubranco}")
            elif i == 8:
                relatoriox.write(f"{Ularanja}")
            elif i == 9:
                relatoriox.write(f"{Uroxo}")
            elif i == 10:
                relatoriox.write(f"{Uamarelo}")
                
        relatoriox.write("\nAnálise final\n")
        total = []
        for xb in dados:
            multi = xb
            total.append(multi)
        relatoriox.write(f"Quantidade de Uniformes comprada no total: {len(total)*10} \n \n")
            #############################################################################################
            
        for i in dados:
            if dados.count(i) == parametro and i == 1:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Azul:\n")
                relatoriox.write(Azul)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 2:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Preto:\n")
                relatoriox.write(Preto)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 3:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Marrom:\n")
                relatoriox.write(Marrom)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 4:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Verde:\n")
                relatoriox.write(Verde)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 5:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Rosa:\n")
                relatoriox.write(Rosa)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 6:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Cinza:\n")
                relatoriox.write(Cinza)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 7:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Branco:\n")
                relatoriox.write(Branco)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 8:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Laranja:\n")
                relatoriox.write(Laranja)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 9:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Roxo:\n")
                relatoriox.write(Roxo)
                contagem = i
                break
            elif dados.count(i) == parametro and i == 10:
                relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Amarelo:\n")
                relatoriox.write(Amarelo)
                contagem = i
                break
        
    
    sleep(2)
    print("...")
    sleep(1)
    print("...")
    sleep(2)
    os.system('clear')
    #########################################################################################################
    #########################################################################################################
    #########################################################################################################
    #########################################################################################################
    
    
    #####
    #####
    

PIX = False
while not PIX:
    print('''           
    APAGAR INFORMAÇÕES  |  PARA ALTERAR UMA INFORMAÇÃO |  VISUALIZAR E SALVAR  | FINALIZAR PROGRAMA
           (1)          |              (2)             |           (3)         |         (4)
    
    
    ''')
    ##############################################################################################################
        
    def Continue():
        global dados
        cond2 = False
        while not cond2:
            try:
                X=int(input("\n Digite aqui: "))
                while not X in [1,2,3,4]:
                    os.system('clear')
                    print("Número inválido. Digite novamente.")
                    X = int(input("Digite um número: "))
                cond2 = True
                    
            except:
                print("tente novamente!")
                sleep(1.8)
                os.system('clear')
        
        os.system('clear')
        
        if X == 1:
            with open('relatoriox.txt','w') as relatoriox:
                relatoriox.truncate(0)
            print("Informações apagadas com sucesso!")
        
        ######################################    
        
        elif X == 2:
            print("Suas lista de pedidos atuais são: ")
            for i in dados:
                if i == 1:
                    print(Azul)
                    break
            for i in dados:
                if i == 2:
                    print(Preto)
                    break
            for i in dados:
                if i == 3:
                    print(Marrom)
                    break
            for i in dados:
                if i == 4:
                    print(Verde)
                    break
            for i in dados:
                if i == 5:
                    print(Rosa)
                    break
            for i in dados:
                if i == 6:
                    print(Cinza)
                    break
            for i in dados:
                if i == 7:
                    print(Branco)
                    break
            for i in dados:
                if i == 8:
                    print(Laranja)
                    break
            for i in dados:
                if i == 9:
                    print(Roxo)
                    break
            for i in dados:
                if i == 10:
                    print(Amarelo)
                    break
            
            total = []
            for xb in dados:
                multi = xb
                total.append(multi)
            print(f"Quantidade de Uniformes comprada no total: {len(total)*10} \n \n")
            print(f"A SEQUECIA ATUAL DO número do seu pedido é: {dados}")
            sleep(2)
            print("...")
            sleep(1)
            print("...")
            sleep(2)
            os.system('clear')
            print(f"A SEQUECIA ATUAL DO número do seu pedido é: {dados}") 
            print(" ")
            print("Digite novamente a sequencia do pedido com as alterações desejadas abaixo ou digite um novo pedido.  ")
            validation = False
            while not validation:
                try:
                    entrada = input("Digite os números em sequência separados por vírgula:\nDigite aqui: ")
                    Log = int(len(entrada))
                    if Log == 1:
                        raise ValueError("Este é um erro forçado.")
                    dados = [int(valor.strip()) for valor in entrada.split(",")]
                    for z in dados:
                        if z > 10 or z < 1:
                            raise ValueError("Este é um erro forçado.")
                    for x in dados:
                        if not x == int(x):
                            raise ValueError("Este é um erro forçado.")
                    validation = True
                except:
                    print("Números inválidos!\n Lembre-se de fazer referencia apenas aos números dos uniformes (do 1 ao 10)")
                    sleep(1.8)
                    os.system('clear')

        if X == 4:
            os.system('clear')
            print("Programa finalizado com sucesso!")
            
            with open('relatoriox.txt','w') as relatoriox:
                relatoriox.write(f"Foram analisados os {len(dados)} elementos da lista ")
                relatoriox.write(f"\n\nA média é {media}\n A mediana é {mediana}\n E por fim a(as) moda(s) é(são):{moda}.\n")
                relatoriox.write(f"\nO 1º Quartil é igual a {quartis[0]}\n\n O 2º Quartil é igual a {quartis[1]}\n\n O terceiro quartil é igual a {quartis[2]}. ")
                relatoriox.write("\nVisao Geral\n")
                dadosx = list(set(dados))
                for i in dadosx:
                    if i == 1:
                        relatoriox.write(f"{Uazul}")
                    elif i == 2:
                        relatoriox.write(f"{Upreto}")
                    elif i == 3:
                        relatoriox.write(f"{Umarrom}")
                    elif i == 4:
                        relatoriox.write(f"{Uverde}")
                    elif i == 5:
                        relatoriox.write(f"{Urosa}")
                    elif i == 6:
                        relatoriox.write(f"{Ucinza}")
                    elif i == 7:
                        relatoriox.write(f"{Ubranco}")
                    elif i == 8:
                        relatoriox.write(f"{Ularanja}")
                    elif i == 9:
                        relatoriox.write(f"{Uroxo}")
                    elif i == 10:
                        relatoriox.write(f"{Uamarelo}")
                        
                relatoriox.write("\nAnálise final\n")
                total = []
                for xb in dados:
                    multi = xb
                    total.append(multi)
                relatoriox.write(f"Quantidade de Uniformes comprada no total: {len(total)*10} \n \n")
                    #############################################################################################
                    
                for i in dados:
                    if dados.count(i) == parametro and i == 1:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Azul:\n")
                        relatoriox.write(Azul)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 2:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Preto:\n")
                        relatoriox.write(Preto)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 3:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Marrom:\n")
                        relatoriox.write(Marrom)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 4:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Verde:\n")
                        relatoriox.write(Verde)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 5:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Rosa:\n")
                        relatoriox.write(Rosa)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 6:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Cinza:\n")
                        relatoriox.write(Cinza)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 7:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Branco:\n")
                        relatoriox.write(Branco)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 8:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Laranja:\n")
                        relatoriox.write(Laranja)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 9:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Roxo:\n")
                        relatoriox.write(Roxo)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 10:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Amarelo:\n")
                        relatoriox.write(Amarelo)
                        contagem = i
                        break
            exit()
            PIX= True
        
        
        
        
    
        
        if X == 3:
            with open('relatoriox.txt','w') as relatoriox:
                relatoriox.truncate(0)
            print("Suas lista de pedidos atuais são: ")
            for i in dados:
                if i == 1:
                    print(Azul)
                    break
            for i in dados:
                if i == 2:
                    print(Preto)
                    break
            for i in dados:
                if i == 3:
                    print(Marrom)
                    break
            for i in dados:
                if i == 4:
                    print(Verde)
                    break
            for i in dados:
                if i == 5:
                    print(Rosa)
                    break
            for i in dados:
                if i == 6:
                    print(Cinza)
                    break
            for i in dados:
                if i == 7:
                    print(Branco)
                    break
            for i in dados:
                if i == 8:
                    print(Laranja)
                    break
            for i in dados:
                if i == 9:
                    print(Roxo)
                    break
            for i in dados:
                if i == 10:
                    print(Amarelo)
                    break
            
            total = []
            for xb in dados:
                multi = xb
                total.append(multi)
            print(f"Quantidade de Uniformes comprada no total: {len(total)*10} \n \n")
            print(f"A SEQUECIA ATUAL DO número do seu pedido é: {dados}")
            
            with open('relatoriox.txt','w') as relatoriox:
                for i in dados:
                    if dados.count(i) == parametro and i == 1:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Azul:\n")
                        relatoriox.write(Azul)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 2:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Preto:\n")
                        relatoriox.write(Preto)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 3:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Marrom:\n")
                        relatoriox.write(Marrom)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 4:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Verde:\n")
                        relatoriox.write(Verde)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 5:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Rosa:\n")
                        relatoriox.write(Rosa)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 6:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Cinza:\n")
                        relatoriox.write(Cinza)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 7:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Branco:\n")
                        relatoriox.write(Branco)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 8:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Laranja:\n")
                        relatoriox.write(Laranja)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 9:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Roxo:\n")
                        relatoriox.write(Roxo)
                        contagem = i
                        break
                    elif dados.count(i) == parametro and i == 10:
                        relatoriox.write("A maior quantidade de uniformes comprados é referente à cor Amarelo:\n")
                        relatoriox.write(Amarelo)
                        contagem = i
                        break
            
    
            
    Continue()


    
    
    sleep(2)
    print("...")
    sleep(1)
    print("...")
    sleep(2)
    os.system('clear')