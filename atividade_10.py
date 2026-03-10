import os
os.system('cls')

print('''
      
Álcool          | Até 25 litros, desconto de 2% por litro
                  Acima de 25 litros, desconto de 4% por litro  
Gasolina        | Até 25 litros, desconto de 3% por litro
                  Acima de 25 litros, desconto de 5% por litro  
''')

litros = float(input('Insira a quantidade de litros: '))
tipo = input('Insira o tipo do combustivel A alcool G gasolina: ')

if tipo == 'A':
    preco = 3.79
    if litros <= 25:
        desconto = 0.02
    else:
        desconto = 0.04
if tipo == 'G':
    preco = 6.59
    if litros <= 25:
        desconto = 0.05
valor = litros * preco
valor_final = valor - (valor * desconto)

print('Valor a pagar: ', valor_final)
