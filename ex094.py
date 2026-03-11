ficha = {}
dados = []
media = 0    

while True:
    ficha['nome'] = str(input('Nome: '))
    sexo = ' '

    while sexo not in 'FM':
        sexo = str(input('Sexo [F/M]: ')).upper()[0].strip()

        if sexo not in 'FM':
            print('ERRO!, Digite apenas M ou F')

        ficha['sexo'] = sexo

    ficha['idade'] = int(input('Idade: '))
    media += ficha['idade']

    op = ' '
    while op not in 'SN':
        op = str(input('Continuar [S/N]')).upper()[0].strip()

        if op not in 'SN':
            print('ERRO!, Digite apenas S ou N')

    dados.append(ficha.copy())
    if op == 'N':
        break


media /= len(dados)

print(f'A) Ao todo temos {len(dados)} pessoas cadastradas')
print(f'B) A média de idade é de {media:.2f} anos')
print(f'C) As mulheres cadastradas foram ', end=' ')

for i in dados:
    if i['sexo'] == 'F':
        print(i['nome'], end=' ')

print()

print('O nome das pessoas que estão acima da média é:')
for i in dados:
    if i['idade'] > media:
        for k, v in i.items():
            print(f'{k} = {v}; ', end='')

