temp = []
princ = []
menor = maior = 0

while True:
    temp.append(str(input('Nome: ')))
    temp.append(float(input('Peso: ')))
    
    if len(princ) == 0:
        maior = menor = temp[1]
    else:
        if temp[1] > maior:
            maior = temp[1]
        if temp[1] < menor:
            menor = temp[1]
    princ.append(temp[:])
    temp.clear()

    resp = ' '
    while resp not in 'SN':
        resp = str(input('Deseja continuar: [S/N] ')).upper().strip()[0]

    if resp == 'N':
        break

print(f'Foram cadastradas {len(princ)} pessoas')
print(f'O maior peso foi de {maior}Kg. As pessoas com maior peso são ', end='')
for p in princ:
    if p[1] == maior:
        print(p[0], end=' ')
print()
print(f'O menor peso foi de {menor}Kg. As pessoas com o menor peso são ', end='')
for p in princ:
    if p[1] == menor:
        print(p[0], end=' ')
print()
