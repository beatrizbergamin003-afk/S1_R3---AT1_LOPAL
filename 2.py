# ler 3 números
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
c = float(input("Digite o terceiro número: "))

# Começar assumindo que o primeiro é maior e menor
maior = a
menor = a

# verificar maior
if b > maior:
    maior = b 
if c > maior:
    maior = c

# verificar menor 
if b < menor:
    menor = b 
if c < menor:
    menor = c

print("O maior número é:", maior)
print("O menor número é:", menor)
