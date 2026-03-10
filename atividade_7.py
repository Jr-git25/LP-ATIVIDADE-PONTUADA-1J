import os
os.system('cls')

produto = input('Insira o nome do produto: ')
quantidade = int(input('Insira a qunatidade do produto: '))
preço_produto = float(input('Insira o preço: '))

if quantidade <= 5:
    print("Voce ganhou um desconte de 2%")
elif quantidade > 5 and quantidade <= 10:
    print("Voce ganhou um desconto de 3%")
elif quantidade > 10:
    print("Voce ganhou um desconto de 5%")