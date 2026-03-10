import os
os.system('cls')

a = int(input("Insira o valor: "))
b = int(input("Insira o valor: "))

if a == b:
    soma = a + b
    print("Os valores sao iguais")
    print("A soma e: ", soma)
else:
    print("Os valores sao diferentes")
if a != b:
    multiplicacao = a * b
    print("Os valores nao sao iguais")
    print("A soma e: ", multiplicacao)