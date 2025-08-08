import math

historico_operacoes = []

def calculos_binomiais(n, p):
    tabela_frequencias = []
    for k in range(n+1):
        probabilidade = math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
        tabela_frequencias.append((k, probabilidade))
    return tabela_frequencias

def calculos_normais(media, desvio_padrao):
    tabela_probabilidades = []
    for x in range(int(media - desvio_padrao), int(media + desvio_padrao) + 1):
        probabilidade = (1 / (desvio_padrao * math.sqrt(2 * math.pi))) * math.exp(-0.5 * ((x - media) / desvio_padrao) ** 2)
        tabela_probabilidades.append((x, probabilidade))
    return tabela_probabilidades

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
    print("\n---- MENU ----")
    print("a) Cálculos para modelo de probabilidade Binomial")
    print("b) Cálculos para modelo de probabilidade Normal")
    print("c) Mostrar histórico de operações")
    print("d) Apagar uma operação")
    print("e) Apagar todas as operações")
    print("f) Sair do programa")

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

        tabela_binomial = calculos_binomiais(n, p)
        adicionar_operacao(f"Cálculos binomiais para n={n}, p={p}")
        print("Tabela de distribuição de frequências binomiais:")
        for k, probabilidade in tabela_binomial:
            print(f"k: {k}, Probabilidade: {probabilidade}")

    elif opcao == "b":
        media = float(input("Digite o valor da média: "))
        desvio_padrao = float(input("Digite o valor do desvio padrão: "))

        tabela_normal = calculos_normais(media, desvio_padrao)
        adicionar_operacao(f"Cálculos normais para média={media}, desvio padrão={desvio_padrao}")
        print("Tabela de probabilidades normais:")
        for x, probabilidade in tabela_normal:
            print(f"x: {x}, Probabilidade: {probabilidade}")

    elif opcao == "c":
        mostrar_historico()

    elif opcao == "d":
        mostrar_historico()
        indice = int(input("Digite o índice da operação que deseja apagar: "))
        apagar_operacao(indice)

    elif opcao == "e":
        apagar_todas_operacoes()

    elif opcao == "f":
        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida! Digite uma opção válida.")

print("Programa encerrado.")
