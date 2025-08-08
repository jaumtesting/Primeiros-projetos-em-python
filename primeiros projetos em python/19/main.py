import math
import os
yellow = '\033[33m'
deffault= '\033[0m'
from time import sleep



print(f"{yellow}By: João Eduardo de Jesus Oliveira\n RA:2920482221001 / ADS- 2ºSEMESTRE 2023 \n{deffault}")
print("olá, seja bem vindo!")
sleep(1)
print("...")
sleep(1)
os.system('clear')

print("Código feito sem o uso da biblioteca scipy.stat")
sleep(1.8)
os.system('clear')
historico_operacoes = []

def comb(n, r):
    # Função para calcular o coeficiente binomial
    if r > n:
        return 0
    res = 1
    for i in range(min(r, n - r)):
        res *= n - i
        res //= i + 1
    return res

def calculos_binomiais(n, p, k):
    probabilidade_acumulada = 0
    for x in range(k + 1):
        probabilidade = comb(n, x) * (p ** x) * ((1 - p) ** (n - x))
        probabilidade_acumulada += probabilidade
    return probabilidade_acumulada

def calculos_binomiais_inverso(n, p, k):
    probabilidade_acumulada = 0
    for x in range(k, n + 1):
        probabilidade = comb(n, x) * (p ** x) * ((1 - p) ** (n - x))
        probabilidade_acumulada += probabilidade
    return probabilidade_acumulada

def calculos_normais(media, desvio_padrao, valor):
    # Função para calcular a probabilidade acumulada para uma distribuição normal
    z = (valor - media) / desvio_padrao
    probabilidade_acumulada = (1 + math.erf(z / math.sqrt(2))) / 2
    return probabilidade_acumulada

def adicionar_operacao(operacao):
    historico_operacoes.append(operacao)

def mostrar_historico():
    if historico_operacoes:
        print("Histórico de operações:")
        for i, operacao in enumerate(historico_operacoes, start=1):
            print(f"{i}. {operacao}")
    else:
        print("Nenhuma operação registrada.")

def apagar_operacao(indice):
    if 1 <= indice <= len(historico_operacoes):
        operacao_removida = historico_operacoes.pop(indice - 1)
        print(f"Operação {operacao_removida} removida.")
    else:
        print("Índice inválido.")

def apagar_todas_operacoes():
    historico_operacoes.clear()
    print("Todas as operações foram removidas.")

# Loop principal do programa
while True:
    os.system('clear')
    print("\n---- MENU ----")
    print("a) Cálculos para modelo de probabilidade Binomial")
    print("b) Cálculos para modelo de probabilidade Normal")
    print("c) Mostrar histórico de operações")
    print("d) Apagar uma operação")
    print("e) Apagar todas as operações")
    print("f) Sair do programa e obter txt")

    opcao = input("Escolha uma opção: ")

    if opcao == "a":
        while True:
            try:
                p = float(input("Digite o valor de p (probabilidade de sucesso): "))
                if p < 0 or p > 1:
                    raise ValueError
                break
            except ValueError:
                print("Valor inválido! O valor de p deve ser um número entre 0 e 1.")

        while True:
            try:
                n = int(input("Digite o valor de n (número de tentativas): "))
                if n < 0:
                    raise ValueError
                break
            except ValueError:
                print("Valor inválido! O valor de n deve ser um número inteiro não negativo.")

        while True:
            try:
                k = int(input("Digite o valor de k (número de eventos desejados): "))
                if k < 0 or k > n:
                    raise ValueError
                break
            except ValueError:
                print("Valor inválido! O valor de k deve ser um número inteiro entre 0 e n.")

        probabilidade = calculos_binomiais(n, p, k)
        adicionar_operacao(f"Cálculos binomiais para n={n}, p={p}, k={k}")
        resultado_principal = probabilidade >= 0.5  # Verifica se a probabilidade é maior ou igual a 0.5
        resultado_bruto = f"Probabilidade: {probabilidade:.4f}, Resultado principal: {resultado_principal}"
        resultado_porcentagem = f"Probabilidade: {probabilidade * 100:.2f}%, Resultado principal: {resultado_principal}"
        print(f"Resultado: {resultado_bruto} ({resultado_porcentagem})")

        # Cálculo da tabela bruta de distribuição de frequências
        tabela_bruta = []
        for x in range(k + 1):
            probabilidade_x = comb(n, x) * (p ** x) * ((1 - p) ** (n - x))
            tabela_bruta.append((x, probabilidade_x))

        # Adicionando a tabela bruta ao relatório
        with open("relatorio.txt", "a") as relatorio:
            relatorio.write(f"Operação: Cálculos binomiais para n={n}, p={p}, k={k}\n")
            relatorio.write(f"Resultado: {resultado_bruto} ({resultado_porcentagem})\n")
            relatorio.write("Tabela Bruta de Distribuição de Frequências:\n")
            relatorio.write("x\tProbabilidade\n")
            for x, probabilidade_x in tabela_bruta:
                relatorio.write(f"{x}\t{probabilidade_x:.4f}\n")
            relatorio.write("\n")

        input("Pressione Enter para continuar...")

    elif opcao == "b":
        while True:
            try:
                media = float(input("Digite o valor da média: "))
                desvio_padrao = float(input("Digite o valor do desvio padrão: "))
                valor = float(input("Digite o valor para cálculo de probabilidade: "))
                break
            except ValueError:
                print("Valor inválido! Digite números válidos.")

        probabilidade = calculos_normais(media, desvio_padrao, valor)
        adicionar_operacao(f"Cálculos normais para média={media}, desvio padrão={desvio_padrao}, valor={valor}")
        resultado_principal = probabilidade >= 0.5  # Verifica se a probabilidade é maior ou igual a 0.5
        resultado_bruto = f"Probabilidade: {probabilidade:.4f}, Resultado principal: {resultado_principal}"
        resultado_porcentagem = f"Probabilidade: {probabilidade * 100:.2f}%, Resultado principal: {resultado_principal}"
        print(f"Resultado: {resultado_bruto} ({resultado_porcentagem})")

        # Adicionando os resultados ao relatório
        with open("relatorio.txt", "a") as relatorio:
            relatorio.write(f"Operação: Cálculos normais para média={media}, desvio padrão={desvio_padrao}, valor={valor}\n")
            relatorio.write(f"Resultado: {resultado_bruto} ({resultado_porcentagem})\n\n")

        input("Pressione Enter para continuar...")

    elif opcao == "c":
        mostrar_historico()
        input("Pressione Enter para continuar...")

    elif opcao == "d":
        mostrar_historico()
        indice = int(input("Digite o índice da operação que deseja apagar: "))
        apagar_operacao(indice)
        input("Pressione Enter para continuar...")

    elif opcao == "e":
        apagar_todas_operacoes()
        input("Pressione Enter para continuar...")

    elif opcao == "f":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida! Digite uma opção válida.")
        input("Pressione Enter para continuar...")

print("Programa encerrado.")
print("O relatório está disponível no arquivo relatorio.txt.")

