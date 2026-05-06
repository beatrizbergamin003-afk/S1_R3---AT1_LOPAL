import os
os.system('cls')

nome = input("Nome: ")
while len(nome) <= 3:
    nome = input("Nome inválido, digite de novo: ")

idade = int(input("Idade: "))
while idade < 0 or idade > 150:
    idade = int(input("Idade Inválida, digite de novo: "))

salario = float(input("Salário: "))
while salario <= 0:
    salario = float(input("Salário inválido, digite de novo:. "))

sexo = input("Sexo (f/m): ")
while sexo != "f" and sexo != "m":
    sexo = input("Errado, digite f ou m: ")


ec = input("Estado civil (s/c/v/d): ")
while ec != "s" and ec != "c" and ec != "v" and ec != "d":
  ec = input("Errado, digite s, c, v ou d: ")
  print("ok")