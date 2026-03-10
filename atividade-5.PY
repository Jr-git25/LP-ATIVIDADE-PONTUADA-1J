import os
os.system('cls')

a = int(input("Insira o primeiro valor: "))
b = int(input("Insira o segundo valor: "))
operador = input("Digite o operador: ")

if operador == '*':
    print(f'{a * b}')
elif operador == '-':
    print(f"{a - b}")
elif operador == '+':
    print(f"{a + b}")
elif operador == '/':
    print(f"{a / b}")

