import os
os.system('cls')

n = int(input("Digite quantos termos da sequência de Fibonacci você quer ver: "))

a = 1
b = 1

if n <= 0:
    print("Número inválido")
elif n == 1:
    print(a)
else:
    print(a)
    print(b)

    for i in range(n - 2):
        c = a + b
        print(c)
        a = b
        b = c