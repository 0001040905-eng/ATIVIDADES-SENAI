numero = int(input("digite um número inteiro: "))

if numero % 2 == 0:
    print("O número e par!")
else:
    print("O número e ímpar!")


print("\nmultiplos de 3 entre 1 e 50:")

for numero in range(1, 51):
    if numero % 3 == 0:
        print(numero)

print("\n- Cálculo da média do aluno -")

nota1 = float(input("digite a primeira nota: "))
nota2 = float(input("digite a segunda nota: "))
nota3 = float(input("digite a terceira nota: "))
nota4 = float(input("digite a quarta nota: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

print("a media do aluno e:", media)

if media > 7:
    print("aluno aprovado!")
elif media > 5:
    print("aluno em recuperação, MUITO BURRO")
else:
    print("aluno reprovado, MUITO MAIS BURRO")
