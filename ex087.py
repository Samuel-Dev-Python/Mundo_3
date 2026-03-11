matriz = [[0, 0, 0],
            [0, 0, 0],
                [0, 0, 0]]
soma_par = soma_colu =  maior_lin = 0

for l in range(3):
    for c in range(3):
        matriz[l][c] = int(input(f'Digite um valor para [{l}, {c}]'))

for l in range(3):
    for c in range(3):
        print(f'[{matriz[l][c]:^5}]', end='')

        if matriz[l][c] % 2 == 0:
            soma_par += matriz[l][c]

        if matriz[l][c] == matriz[l][2]:
            soma_colu += matriz[l][2]

        if l == 1:
            maior_lin = matriz[1][c]
        else:
            if matriz[1][c] > maior_lin:
                maior_lin = matriz[1][c]
    print()

print(f'A soma de todos os números pares é {soma_par}')
print(f'A soma dos valores da terceira coluna {soma_colu}')
print(f'O maior valor da segunda linha foi {maior_lin}')
