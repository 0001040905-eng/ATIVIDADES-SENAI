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

