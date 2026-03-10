import os
os.system('cls')

morango = float(input("Insira a quantidade de morango em Kg: "))
maca = float(input("Insira a qauntidade de maca em Kg: "))
valor = float(input('Insira o valor'))
quantidade = int(input("Insira a quantidade: "))

total = valor * quantidade

print('''


                 Até 5 Kg        |       Acima de 5 Kg   
Morango       R$ 2.50 por Kg     |      R$ 2.20 por Kg    
Maçã          R$ 1.80 por Kg     |      R$ 1.50 por Kg





      ''')

if morango <= 5:
    valor = 2.50
elif morango >= 5:
    valor = 2.20
if maca <= 5:
    valor = 1.80
elif maca >= 5:
    valor = 1.50

print("Total: ", total)