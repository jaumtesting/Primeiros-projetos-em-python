import math
import os

#RA:
#NOME:

#ANÁLISE DE PROBABILIDADE BINOMIAL E NORMAL
os.system('clear')
historico_operacoes = []

def combinatoria(n, r):
    # Função para calcular o coeficiente binomial
    if r > n:
        return 0
    resultado = 1
    for i in range(min(r, n - r)):
        resultado *= n - i
        resultado //= i + 1
    return resultado

def calcular_probabilidade_binomial(n, p, k):
    probabilidade_acumulada = 0
    for x in range(k + 1):
        probabilidade = combinatoria(n, x) * (p ** x) * ((1 - p) ** (n - x))
        probabilidade_acumulada += probabilidade
    return probabilidade_acumulada

def calcular_probabilidade_binomial_inversa(n, p, k):
    probabilidade_acumulada = 0
    for x in range(k, n + 1):
        probabilidade = combinatoria(n, x) * (p ** x) * ((1 - p) ** (n - x))
        probabilidade_acumulada += probabilidade
    return probabilidade_acumulada

def calcular_probabilidade_normal(media, desvio_padrao, valor):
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
    print("1) Cálculos para Distribuição Binomial")
    print("2) Cálculos para Distribuição Normal")
    print("3) Mostrar histórico de operações")
    print("4) Apagar uma operação")
    print("5) Apagar todas as operações")
    print("6) Gerar relatório em txt")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        while True:
            try:
                p = float(input("Digite o valor de p (probabilidade de sucesso): "))
                if not 0 <= p <= 1:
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
                if not 0 <= k <= n:
                    raise ValueError
                break
            except ValueError:
                print("Valor inválido! O valor de k deve ser um número inteiro entre 0 e n.")

        probabilidade = calcular_probabilidade_binomial(n, p, k)
        adicionar_operacao(f"Cálculos binomiais para n={n}, p={p}, k={k}")
        resultado_principal = probabilidade >= 0.5  # Verifica se a probabilidade é maior ou igual a 0.5
        resultado_bruto = f"Probabilidade: {probabilidade:.4f}, Resultado principal: {resultado_principal}"
        resultado_porcentagem = f"Probabilidade: {probabilidade * 100:.2f}%, Resultado principal: {resultado_principal}"
        print(f"Resultado: {resultado_bruto} ({resultado_porcentagem})")

        # Cálculo da tabela bruta de distribuição de frequências
        tabela_bruta = []
        for x in range(k + 1):
            probabilidade_x = combinatoria(n, x) * (p ** x) * ((1 - p) ** (n - x))
            tabela_bruta.append((x, probabilidade_x))

        # Adicionando a tabela bruta ao relatório
        with open("relatorio.txt", "a") as relatorio:
            relatorio.write(f"Operação: Cálculos binomiais para n={n}, p={p}, k={k}\n")
            relatorio.write(f"Resultado: {resultado_bruto} ({resultado_porcentagem})\n")
            relatorio.write("Tabela Bruta de Distribuição de Frequências:\n")
            relatorio.write("x (Eventos)\tProbabilidade (%)\n")
            for x, probabilidade_x in tabela_bruta:
                relatorio.write(f"{x}\t{probabilidade_x:.4f}\n")
            relatorio.write("\n")

        input("Pressione Enter para continuar...")

    elif opcao == "2":
        while True:
            try:
                media = float(input("Digite o valor da média: "))
                desvio_padrao = float(input("Digite o valor do desvio padrão: "))
                valor = float(input("Digite o valor para cálculo de probabilidade: "))
                break
            except ValueError:
                print("Valor inválido! Digite números válidos.")

        probabilidade = calcular_probabilidade_normal(media, desvio_padrao, valor)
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

    elif opcao == "3":
        mostrar_historico()
        input("Pressione Enter para continuar...")

    elif opcao == "4":
        mostrar_historico()
        while True:
            try:
                indice = int(input("Digite o índice da operação que deseja apagar: "))
                break
            except ValueError:
                print("Índice inválido! Digite um número inteiro válido.")
        apagar_operacao(indice)
        input("Pressione Enter para continuar...")

    elif opcao == "5":
        confirmacao = input("Tem certeza de que deseja apagar todas as operações? (S/N): ")
        if confirmacao.lower() == "s":
            apagar_todas_operacoes()
        input("Pressione Enter para continuar...")

    elif opcao == "6":
        print("Gerando relatório em txt...")
        break

    else:
        print("Opção inválida! Digite um número válido.")
        input("Pressione Enter para continuar...")

# Estilizando a tabela no relatório
with open("relatorio.txt", "r") as relatorio:
    linhas_relatorio = relatorio.readlines()

linhas_relatorio_estilizadas = []
for linha in linhas_relatorio:
    linha_estilizada = linha.replace("x", "x (Eventos)")
    linha_estilizada = linha_estilizada.replace("Probabilidade", "Probabilidade (%)")
    linhas_relatorio_estilizadas.append(linha_estilizada)

# Sobrescrevendo o relatório com a tabela estilizada
with open("relatorio.txt", "w") as relatorio:
    for linha in linhas_relatorio_estilizadas:
        relatorio.write(linha)

print("Relatório gerado com sucesso! O arquivo 'relatorio.txt' foi atualizado.")
