import os
os.system('cls')


valor_A = int(input('Insira o valor desejado: '))
valor_B = int(input('Insira o valor desejado: '))
valor_C = int(input('Insira o valor desejado: '))

soma = valor_A + valor_B

if soma < valor_C:
    print("O valor de C e maior")
else:
    print("E menor que C")