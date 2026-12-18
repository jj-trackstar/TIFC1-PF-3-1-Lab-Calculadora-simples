continuar = "s"
while continuar == "s":
    print("""=== CALCULADORA ===""")
    print("""
    1 - adição
    2 - subtração
    3 - multiplicação
    4 - divisão
    """)
    op = int(input("Escolha uma operação: "))
    n1 = float(input("Digite Um numero: "))
    n2 = float(input("Digite um segundo numero: "))

    if op == 1:
        print("Resultado:", n1 + n2)
    elif op == 2:
        print("Resultado:", n1 - n2 )
    elif op == 3:
        print("Resultado:", n1 * n2)
    elif op == 4:
        if n2 == 0:   
            print("Não é possível dividir por zero.")
        else:
            print("Resultado:", n1 / n2)
    else:
        print("Operação inválida.")

    continuar = input("Deseja continuar?(S/N) ")
print("calculadora encerrada.")