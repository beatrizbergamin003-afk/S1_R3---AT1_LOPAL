import os
os.system('cls')

n = int(input("Digite um número: "))

f = 1

for i in range(1, n+1):
    f = f * i 
print("Resultado:", f)