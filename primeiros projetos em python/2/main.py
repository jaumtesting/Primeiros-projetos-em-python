#Trabalho by: João Eduardo
#RA:2920482221001 - ADS 2º SEMESTRE- 2023
vermelho = '\033[91m'
verde = '\033[92m'
azul = '\033[94m'
amarelo = '\033[93m'
magenta = '\033[95m'
ciano = '\033[96m'
branco = '\033[97m'

cor_padrao = '\033[0m'




from time import sleep
import os




print(f"{amarelo}Seja bem vindo!{cor_padrao}")
sleep(1)
print("Abaixo será apresentado uma análise, baseada na Análise de Pareto, de um arquivo txt.")
sleep(2)
print("-------------Loading---------------")
sleep(0.8)
print(".", end=" ")
sleep(0.2)
print(".", end=" ")
sleep(0.1)
print(".")

sleep(2)
os.system('clear')

with open('dados.txt', 'r') as file:
    dados = file.readlines()


px = []
x = []

for lin in dados:
    px.append(lin.strip().split(','))
countpx = len(px)

dados = set(list(dados))

for line in dados:
    x.append(line.strip().split(','))

zcc = len(x)

os.system('clear')

print(f"{verde}             -#Trabalho by: João Eduardo-          ")
print(f"     #RA:2920482221001 - ADS 2º SEMESTRE- 2023    {cor_padrao} ")

print("\ncalculando resultado final...")
sleep(2)
os.system('clear')

Categoriasdefalhas = {}
for i in px:
    tupla_categoria = tuple(i)
    Categoriasdefalhas[tupla_categoria] = px.count(i)

print(f"Ocorrências de cada categoria:\n{Categoriasdefalhas} ")
os.system('clear')

categoriasord = sorted(Categoriasdefalhas.items(), key=lambda x: x[1], reverse=True)

categoriasdi = {}
for item in categoriasord:
    categoriasdi[item[0]] = item[1]

table_header = ["Tipos de Falhas", "Ocorrências", "FR(%)", "FR ACUMULADA(%)"]
table_data = []
valores = list(categoriasdi.values())

frequencia = []
for l in valores:
    a = l / countpx * 100
    frequencia.append(a)

frequenciaround = [round(num, 2) for num in frequencia]

freqac = []
freqac.append(frequenciaround[0])

for g in range(1, len(frequenciaround)):
    freqac.append(freqac[g-1] + frequenciaround[g])

xb = 0
for chave, valr in categoriasdi.items():
    fr1 = frequenciaround[xb]
    frq1 = freqac[xb]
    table_data.append([chave, valr, fr1, frq1])
    xb += 1

Somfr = sum(frequenciaround)
table_data.append(['Total de casos:', countpx, Somfr, ''])

# A seguir, o código para imprimir a tabela

def print_table(table):
    col_width = [max(len(str(row[i])) for row in table) for i in range(len(table[0]))]
    for row in table:
        print(" | ".join(str(row[i]).ljust(col_width[i]) for i in range(len(row))))

print_table([table_header] + table_data)
