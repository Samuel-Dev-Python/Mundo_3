lista = []

while True:
    lista.append(int(input('Digite um número: ')))
    resp = ' '

    while resp not in 'SN':
            resp = input('Continuar? [S] [N]').upper().strip()[0]

    if resp == 'N':
        break

print(f'Você digitou {len(lista)} elementos')
print(f'Os valores em ordem decrescente são {sorted(lista, reverse=True)}')
if lista.count(5) >= 1:
     print(f'O elemento 5 está na lista')
else:
     print('O elemento 5 não está na lista')