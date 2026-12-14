#Celsius para fahrenheit(c)
def transformar1(a): return a * 1.8 + 32

#KM para Milhas 
def transformar2(a): return a / 1.609344

# KG para Libras
def transformar3(a): return a * 2.20462

#Menu Interativo 
while True:
    a = float(input("\nDigite o valor para a conversão "))
    print("\n       --- conversor---\n")
    print("[1] Celsius para fahrenheit")
    print("[2] KM para Milhas")
    print("[3] KG para Libras")
    print("[0] sair")
    op = input("\nDigite sua opção ")

#Escolha de opções
    if op == "1":
        print(f"\nResultado da conversão: {transformar1(a):.2f}")
    elif op == "2":
         print(f"\nResultado da conversão: {transformar2(a):.2f}")
    elif op == "3":
        print(f"\nResultado da conversão: {transformar3(a):.2f}")
    elif op == "0":
        print("programa finaliado com sucesso")
        break
    else:
        print("AÇÃO NÃO DISPONIVEL!!!")