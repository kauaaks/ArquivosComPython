# ==========================================================
# CONFIGURAÇÃO DA PASTA PADRÃO
# ==========================================================

PASTA = "C:\\temp\\"
ARQ_QUADRADOS = PASTA + "quadrados.txt"
ARQ_FIBONACCI = PASTA + "fibonacci.txt"


# ==========================================================
# EXERCÍCIO 31 → Quadrados de 10 a 150
# ==========================================================

def gravar_quadrado(numero, arquivo):
    arquivo.write(f"{numero}\n")

def gerar_quadrados():
    with open(ARQ_QUADRADOS, "w") as arq:  # sobrescreve sempre
        for n in range(10, 151):
            quadrado = n * n
            gravar_quadrado(quadrado, arq)

    print(f"Quadrados gravados em {ARQ_QUADRADOS}")


# ==========================================================
# EXERCÍCIO 37 → Série de Fibonacci até o N-ésimo termo
# ==========================================================

def gravar_fibonacci(termo, modo):
    with open(ARQ_FIBONACCI, modo) as arq:
        arq.write(f"{termo}\n")

def gerar_fibonacci(n):
    a, b = 0, 1

    # Primeira gravação → zera arquivo
    gravar_fibonacci(a, "w")

    if n > 1:
        gravar_fibonacci(b, "a")

    # Demais termos
    for _ in range(2, n):
        c = a + b
        gravar_fibonacci(c, "a")
        a, b = b, c

    print(f"Série de Fibonacci gravada em {ARQ_FIBONACCI}")


# ==========================================================
# EXERCÍCIO 3 → Ler Fibonacci e mostrar apenas ímpares
# ==========================================================

def validar_impar(num):
    if num % 2 != 0:
        return num
    return -1

def ler_fibonacci_imprimir_impares():
    try:
        with open(ARQ_FIBONACCI, "r") as arq:
            print("\nNúmeros ímpares encontrados:")
            for linha in arq:
                numero = int(linha.strip())
                resultado = validar_impar(numero)
                if resultado != -1:
                    print(resultado)
    except FileNotFoundError:
        print("Arquivo 'fibonacci.txt' não encontrado em C:\\temp\\")


# ==========================================================
# MENU PARA TESTE
# ==========================================================

def menu():
    while True:
        print("\n=== MENU ===")
        print("1 - Gerar quadrados (10 a 150)")
        print("2 - Gerar Fibonacci até N")
        print("3 - Mostrar somente os ímpares da Fibonacci")
        print("0 - Sair")

        opc = input("Escolha: ")

        if opc == "1":
            gerar_quadrados()
        elif opc == "2":
            n = int(input("Digite o valor de N: "))
            gerar_fibonacci(n)
        elif opc == "3":
            ler_fibonacci_imprimir_impares()
        elif opc == "0":
            break
        else:
            print("Opção inválida!")

menu()