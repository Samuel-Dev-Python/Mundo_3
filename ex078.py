lista = []
maior = menor = 0

for i in range(5):
    lista.append(int(input(f'Digite um valor pra posição {i}: ')))

    if i == 0:
        maior = menor = lista[i]
    else:
        if lista[i] > maior:
            maior = lista[i]
        
        if lista[i] < menor:
                menor = lista[i]

print(f'Você digitou os números {lista}')
print(f'Maior Valor = {maior} na posição', end=' ')

for i, v in enumerate(lista):
     if v == maior:
          print(i, end='... ')
print()

print(f'Menor Valor = {menor} na posição', end=' ')

for i, v in enumerate(lista):
     if v == menor:
          print(i, end='... ')
