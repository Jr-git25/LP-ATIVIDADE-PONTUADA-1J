import os
os.system("cls")

n1 = float(input("Insira a primeira nota: "))
n2 = float(input("Insira a segunda nota: "))
soma = n1 + n2
media = soma / 2

if media > 6.0:
    print("PARABENS! aprovado")
elif media <= 4.0:
    print("Recuperaçao")
else:
    print("Reprovado")