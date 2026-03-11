def maior(*lista):
    cont = maior = 0
    while cont < len(lista):
        print(f'{lista[cont]}', end=' ')
        

        if cont == 0:
            maior = lista[cont]
            cont += 1
        else:
            if lista[cont] > maior:
                maior = lista[cont]
            cont += 1
    print(f'Ao todo foram informados {len(lista)} valores')
    print(f'O maior valor informado é {maior}')


dados = [9, 8, 1, 2, 3, 4, 5, 3, 45, 2]
maior(*dados)
