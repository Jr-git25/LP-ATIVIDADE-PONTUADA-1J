import os
os.system("cls")


print('''
    cor         | preço      
    Verde         R$ 10.00
    Azul          R$ 20.00
    Amarelo       R$ 30.00
    Vermelho      R$ 40.00   


      
''')
produto = input("Insira o produto: ")

if produto == "Verde":
    print("O valor e de R$10.00 ")
elif produto == "Azul":
    print("O valor e de R$20.00")
elif produto == "Amarelo":
    print("O valor e de 30.00")
elif produto == "Vermelho":
    print("O valor e de 40.00")