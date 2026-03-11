import os
os.system('cls')

produto = input('Insira o nome do produto: ')
quantidade = int(input('Insira a qunatidade do produto: '))
preço_produto = float(input('Insira o preço: '))
# total
total = quantidade * preço_produto
preço = total - quantidade
print(total)
if quantidade <= 5:
    desconto = total * 0.02
    print("Voce ganhou um desconte de 2%")
elif quantidade > 5 and quantidade <= 10:
    desconto = total * 0.03 
    print("Voce ganhou um desconto de 3%")
elif quantidade > 10:
    desconto = total * 0.05
    print("Voce ganhou um desconto de 5%")

pagamento_total = total - desconto
print(pagamento_total)