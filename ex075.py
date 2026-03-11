lista_valores = tuple(int(input('Digite um número: ')) for i in range(4))
aparicao_nove = lista_valores.count(9)
cont = 0

if aparicao_nove != 0:
    print(f'O 9 aparece {aparicao_nove} vezes')
else:
    print('O 9 não esta na lista!')

for index in range(len(lista_valores)):
    if lista_valores[index] % 2 == 0:
        cont += 1

print(f'O 3 aparece pela primeira vez na posição {lista_valores.index(3) + 1}')    
print(f'Foram digitados {cont} números pares')
