import os
os.system("cls")
# dados
renda = float(input("Insira sua renda mensal: "))
emprestimo = float(input("Insira o valor do emprestimo solicitado: "))
prestacao = float(input('Insira os valores das prestaçoes: '))
# calculos
valor_prestacao = emprestimo / prestacao
limite_emprestimo = renda * 10
limite_prestacao = renda * 0.30

if emprestimo <= limite_emprestimo and valor_prestacao <= limite_prestacao:
    print('Emprestimo pode ser concedido')
else:
    print("Nao pode ser concedido")