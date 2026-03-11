import os
os.system('cls')

morango = float(input("Insira a quantidade de morango em Kg: "))
maca = float(input("Insira a qauntidade de maca em Kg: "))




print('''


                 Até 5 Kg        |       Acima de 5 Kg   
Morango       R$ 2.50 por Kg     |      R$ 2.20 por Kg    
Maçã          R$ 1.80 por Kg     |      R$ 1.50 por Kg





      ''')

if morango <= 5:
    preco_morango = morango * 2.50
else:
    preco_morango = morango * 2.20
if maca <= 5:
    preco_maca = maca * 1.80
else:
    preco_maca = maca * 1.50

total = preco_morango + preco_maca
peso_total = morango + maca

if peso_total >= 10 or total > 15:
    total = total * 0.90
    print("Valor a pagar em R$: ", total)