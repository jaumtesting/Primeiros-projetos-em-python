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





print(f"{yellow}")
#####################################################################################@@@@@@@@@@@@@@@@@@@@@@@
#Start
########################################################################################
try:
    with open('dados.txt', 'r') as arquivo:
        dados = arquivo.read().splitlines()
except:
    print("Insira um arquivo txt nomeado como dados.txt e tente iniciar o programa novamente!")
    exit()
# Remove os caracteres especiais e transforma os valores em inteiros
dados_tratados = [int(valor.replace(',', '').replace('.', '')) for valor in dados]


if len(dados_tratados) == 0:
    print("Por favor, acrescente informações no arquivo dados.txt e inicie novamente o programa!")
    exit()

def media(x):
    totalfun = len(x)
    a = 0
    #soma de valores da lista, seguida da divisão do total de número presentes nela. resultado = média
    for valor in x:
        a += valor
    result = a/totalfun
    #print(f"A méda dos números listados é: {result}")
    
    resultaa = []
    rl=(f"{result:.2f}")
    resultaa.append(rl)
    return resultaa
    
#media(dados_tratados)

###########################################################################################################

#DEFININDO UMA LISTA COM A CONTAGEM DE QUANTAS VEZES APARECEM CADA ELEMENTO DA LISTA
def moda(b):
    x=[]
    for valor in b:
        result= b.count(valor)
        x.append(result)
    
    modas = []
    #ITERANDO A LISTA COM A FUNÇÃO COUNT. SE O VALOR CONTADO REFERENTE A UM ELEMENTO DA ITERAÇÃO DA LISTA FOR == AO MAIOR VALOR DA LISTA DE CONTAGEM, ENTÃO ELE VAI SER INTRODUZIDO EM OUTRA LISTA       
    for element in b:
        if int(b.count(element)) == max(x):
            if int(b.count(element)) > 1:
                modas.append(element)
                
        
    #por causa do metodo utilizado, é possivel que hajam duplicatas referentes ao maior valor da lista, então para garantir que haja apenas uma unica unidade de cada número, utilizarei o metodo set        
    modasv2 = list(set(modas))
    #ao ler a lista nova sem duplicatas, fica fácil descobrir quantas modas estão presentes nela :).
    a = len(modasv2)
    modalist = []
    #estrutura de repetição básica para imprimir o resultado.
    if a <= 0:
        #print(f" Resultado: Amodal, não há modas na lista")
        modalist.append("Amodal = 0")
    elif a > 0 and a < 2 :
        #print(f" Resultado: Moda simples = {modasv2} ")
        #print(f" Há: {a} moda na lista")
        modalist.append("Moda simples = ")
        modalist.append(modasv2)
        
        
    
    elif a > 1 and a < 3 :
        #print(f" Resultado: Bimodal = {modasv2} ")
        #print(f" Há: {a} modas na lista")
        modalist.append("Resultado Bimodal = ")
        modalist.append(modasv2)
   
    elif a > 2:
        #print(f" Resultado: Multimodal = {modasv2} ")
        #print(f" Há: {a} modas na lista")
        modalist.append("Resultado Multimodal = ")
        modalist.append(modasv2)
    
    return modalist

#moda(dados_tratados)

#############################################################################################################

def quartil(c):
    #lista impar
    ultimoelemento = str(c[-1])
    lastnum = int(ultimoelemento[-1])
    
    if lastnum in [1, 3, 5, 7, 9]:
        listaordenada = sorted(c)
        ind = (len(listaordenada) + 1) / 2
        #esse indice corresponde ao ponto médio da lista ao todo
        indice = listaordenada[int(ind+1)]
        
        #lista parte 1 possui o primeiro quartil
        p1 = []
        #lista parte 2 possui o segundo e terceiro quartil
        p2 = []
        
        for x in listaordenada:
            if x < int(ind+1):
                p1.append(x)
                
        for y in listaordenada:
            if y > int(ind+1):
                p2.append(y)
    
        ind1 = (len(p1) + 1) / 2
        #print(f"O primeiro quartil é: {p1[int(ind1-1)]}")
        
        #print(f"A mediana é :{ind+1}")
        
        ind2 = (len(p2) + 1 ) / 2
        
        #print(f"O terceiro quartil é: {p2[int(ind2)-1]}")
        
        ye=int(p1[int(ind1-1)])
        yo=int(ind+1)
        yu=int(p2[int(ind2)-1])
        listax= []
        listax.append(ye)
        listax.append(yo)
        listax.append(yu)
        return listax
    ##################################################################################################
   
    #Quartil- Lista par
    
    elif lastnum in [0, 2, 4, 6, 8]:
        listaordenada = sorted(c)
        indy = (len(listaordenada) / 2)
        indx = (len(listaordenada) -1 ) / 2
        Mediana = (listaordenada[int(indy)] + listaordenada [int(indx)]) / 2
         #lista parte 1 possui o primeiro quartil
        p1x = []
        #lista parte 2 possui o segundo e terceiro quartil
        p2x = []
        
        for x in listaordenada:
            if x < int(Mediana):
                p1x.append(x)
                
        for y in listaordenada:
            if y > int(Mediana):
                p2x.append(y)
        
        qt = int(len(p1x)/ 2) #primeiro valor
        qtb = int(len(p1x)/ 2) + 1
        h = p1x[qt-1]+p1x[qtb-1]
        resultq1= h/2
        
    
        
        qtc = int(len(p2x)/ 2)
        qtcb= int(len(p2x)/ 2) + 1
        lm = p2x[qtc-1] + p2x[qtcb-1]
        resultq3= lm/2
        
        
        
        #print(f"O primeiro quartil é: {resultq1}")
        #print(f"Mediana:{Mediana}"
        #print(f"O terceiro quartil é: {resultq3}")
        f = "/"
        
        #print(f" {f:2}O primeiro quartil é: {resultq1}{f:2} Mediana:{Mediana}{f:2} terceiro quartil é: {resultq3}")
        
        listaxy= []
        listaxy.append(resultq1)
        listaxy.append(Mediana)
        listaxy.append(resultq3)
        return listaxy
        
        
        

#quartil(dados_tratados)

print(f"{deffault}")

print("Você escolhe qual das opções abaixo?")
sleep(0.5)



print()

os.system('clear')
while True:
    try:
        os.system('clear')
        userx=input("Digite (2) Para obter o resultado a partir das funções das bibliotecas do python\nDigite (1) Para obter o resultado a partir das funções feitas pelo programador\n\n------>")
        while not userx == "1":
            while not userx == "2":
                print(f"{yellow} (1) Acesso negado, tente novamente.{deffault}")
                sleep(2)
                os.system('clear')
                userx=input("Digite (2) Para obter o resultado a partir das funções das bibliotecas do python \nDigite (1) Para obter o resultado a partir das funções feitas pelo programador\n\n ")
                break
                while not userx == "2":
                    print(f"{yellow}(1) Acesso negado, tente novamente.{deffault}")
                    sleep(1)
                    os.system('clear')
                    userx=input("Digite (2) Para obter o resultado a partir das funções das bibliotecas do python\nDigite (1) Para obter o resultado a partir das funções feitas pelo programador\n\n------>")
                break
            break
        break  
    except:
        os.system('clear')
        print(f"{yellow}(2) Acesso negado, tente novamente..\n\n{deffault}")
        sleep(2)
    
 
 
 
while True:
    try:
        os.system('clear')
        user=input(str("Digite O nome da Tabela\n\n------>"))
        break
    except:
        os.system('clear')
        print(f"{yellow}Comando inválido, tente novamente..\n\n")
        sleep(2)
        
   
if userx == "1":
    os.system('clear')
    
    
    os.system('clear')
    
    valores =["Média","Moda(s)","1º quartil","mediana","3º quartil"]
    mediafix = media(dados_tratados)
    modaxy = moda(dados_tratados)
    valuee = quartil(dados_tratados)
    modax=str(modaxy[0])
    moday=str(modaxy[1])
    
    
    #comprimento de caracteres
    xpasso=len(moday)
    ypasso=" "*(xpasso)
    
    print("-"*140)
    print("|"," "*35,f"{yellow}|{user}|{deffault}"," "*95)
    print(f"{deffault}")
    print("-"*140)
    print(f"|{valores[0]:<22} |{valores[1]}{ypasso}{ypasso} {valores[2]:>20} |{valores[3]:>25} |{valores[4]:>25}")
    ############################################################################################################
    print(f"|{mediafix[0]:<18} |{modax}{moday} {valuee[0]:>18} {valuee[1]:>25} {valuee[2]:>25}")
    print("-"*140)
    
    
    with open('relatorio.txt','w') as relatorioy:
        relatorioy.write(f"Foram analisados os {len(dados_tratados)} elementos da lista ")
        relatorioy.write(f"A média é {mediafix}, a mediana é {valuee[1]} e por fim a(s) moda(s) é(são):{moday}.  ")
        relatorioy.write(f"O 1º Quartil é igual a {valuee[0]}\n O 2º Quartil é igual a {valuee[1]}\n O terceiro quartil é igual a {valuee[2]}. ")
    
    

elif userx == "2":
    # Calculando as estatísticas
    
    media = statistics.mean(dados_tratados)
    mediana = statistics.median(dados_tratados)
    moda = statistics.mode(dados_tratados)
    quartis = np.percentile(dados_tratados, [25, 50, 75])
    os.system('clear')
    # Imprimindo os resultados em uma tabela com f-string
    print(" "*5,f" {yellow}{user}{deffault}")
    print(f'{"Estatística":<15}{"Valor":<10}')
    print(f'{"Média":<15}{media:<10.2f}')
    print(f'{"Mediana":<15}{mediana:<10}')
    print(f'{"Moda":<15}{moda:<10}')
    print(f'{"1º Quartil":<15}{quartis[0]:<10}')
    print(f'{"2º Quartil":<15}{quartis[1]:<10}')
    print(f'{"3º Quartil":<15}{quartis[2]:<10}')
    
    with open('relatorio.txt','w') as relatoriox:
        relatoriox.write(f"Foram analisados os {len(dados_tratados)} elementos da lista ")
        relatoriox.write(f"A média é {media}, a mediana é {mediana} e por fim a(s) moda(s) é(são):{moda}.  ")
        relatoriox.write(f"O 1º Quartil é igual a {quartis[0]}\n O 2º Quartil é igual a {quartis[1]}\n O terceiro quartil é igual a {quartis[2]}. ")