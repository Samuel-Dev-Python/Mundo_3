lista_num = []
resp = ''

while True:
    lista_num.append(int(input('Digite um número: ')))
    for i in range(len(lista_num)):
        lista_num.count(i) 

        if lista_num.count(i) >= 2:
            lista_num.pop()
            print(lista_num)

    resp = input('Deseja continuar [S] [N]: ').upper().strip()[0]

    while resp not in 'SN':
        resp = input('Deseja continuar [S] [N]: ').upper().strip()[0]

    if resp == 'N':
        break
print(f'Números adicionados na lista {sorted(lista_num)}')
