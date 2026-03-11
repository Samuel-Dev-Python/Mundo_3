lista_temp = [[], []]

for i in range(1, 8):
    num = int(input(f'Digite o {i}° número: '))
    if num % 2 == 0:
        lista_temp[0].append(num)
    else:
        lista_temp[1].append(num)

print(f'Os números pares digitados foram {sorted(lista_temp[0])}')
print(f'Os números ímpares digitados foram {sorted(lista_temp[1])}')