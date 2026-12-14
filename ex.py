def somar(a, b): return a + b
def subtrair(a, b): return a - b
def multiplicar(a, b): return a * b
def dividir(a, b):
    if b == 0 : return "Erro: Não é possivel dividir por zero"
    return a / b

while True:
    op = input("Operações da CCALCULADORA(+-*/) ou s para sair ")
    if op.lower() == "s": break
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))

    if op == "+":
        print(f"O resultado da operação : {somar (a,b)}")
    if op == "-":
        print(f"O resultado da operação : {subtrair (a,b)}")
    if op == "*":
        print(f"O resultado da operação : {multiplicar (a,b)}")
    if op == "/":
        print(f"O resultado da operação : {dividir (a,b)}")