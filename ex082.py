lista_geral = []
lista_par = []
lista_impar = []

while True:
    lista_geral.append(int(input('Digite um número: ')))
    resp = ' '

    while resp not in 'SN':
            resp = input('Continuar? [S] [N]').upper().strip()[0]

    if resp == 'N':
        break
for i in range(len(lista_geral)):
    if lista_geral[i] % 2 == 0:
        lista_par.append(lista_geral[i])
    else:
         lista_impar.append(lista_geral[i])

print(f'A lista completa é {lista_geral}')
print(f'A lista par é {lista_par}')              
print(f'A lista ímpar é {lista_impar}')
