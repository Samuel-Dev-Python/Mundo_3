def contador(inicio, fim, passo):
    print(f'Contagem de {inicio} até {fim} de {passo} em {passo}')

    if passo < 0:
        passo *= -1

    if passo == 0:
        passo = 1

    if inicio < fim:

        cont = inicio
        while cont <= fim:
            print(f'{cont} ', end='')
            cont += passo
        print()

    else:
        
        cont = inicio
        while cont >= fim:
            print(f'{cont} ', end='')
            cont -= passo
        print()


contador(1, 10, 1)
contador(10, 0, 2)

inicio = int(input('Inicio: '))
fim = int(input('Fim: '))
passo = int(input('Passo: '))

contador(inicio, fim, passo)
