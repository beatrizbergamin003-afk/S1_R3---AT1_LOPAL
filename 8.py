import os
os.system('cls')

L = [5, 7, 2, 9, 4, 1, 3]

#tamanho 
tam = 0
for i in L:
    tam = tam + 1
print("Tamanho:", tam)

# maior e menor 
maior = L[0]
menor = L[0]

for i in L: 
    if i > maior:
        maior = i
    if i < menor:
        menor = i

print("Maior:", maior)
print("Menor:", menor)

# soma 
soma = 0 
for i in L:
    soma = soma + i
print("Soma: ", soma)

#ordem crescente (na mão)
crescente = L.copy()

for i in range(len(crescente)):
    for j in range(i + 1, len(crescente)):
        if crescente[i] > crescente[j]:
            temp = crescente[i]
            crescente[i] = crescente[j]
            crescente[j] = temp
print("Crescente:", crescente)

#ordem decrescente 
decrescente = crescente.copy()
decrescente.reverse()

print("Decrescente:", decrescente)