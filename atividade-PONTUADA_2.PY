import os
os.system("cls")

nome = input("Insira o seu nome: ")
genero = input("Insira o seu genero: ")
Estado_civil = input('Insira seu estado Civil: ')

if genero == "feminino" and Estado_civil == "casada":
    
    tempo_de_casada = int(input('Quantos anos tem de casada: '))
    print(f"tempo de casada: {tempo_de_casada} anos")
print("Nome: ", nome)
print("Genero: ", genero)
print("Estado civil: ", Estado_civil)