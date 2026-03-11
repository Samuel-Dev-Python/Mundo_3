temp = []
boletim = []
notas = []
media = 0

while True:
    nome = str(input('Nome: ')).capitalize().strip()
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2) / 2

    temp.append(nome)
    temp.append(media)
    boletim.append(temp[:])
    temp.clear()

    temp.append(nota1)
    temp.append(nota2)
    notas.append(temp[:])
    temp.clear()

    resp = ' '
    while resp not in 'SN':
        resp = str(input('Continuar [S/N]: ')).upper().strip()

    if resp == 'N':
        break

print('=' * 35)
print(f'{"No.":<4}{"Nome:":<10}{"Média:":>8}')

for i, v in enumerate(boletim):
    print(f'{i:<4} {v[0]:<10} {v[1]:>8.1f}')

print('=' * 35)
while True:
    aluno = int(input('Mostrar notas de qual aluno? (999) '))

    if aluno == 999:
        break    

    if aluno > len(notas):
        print('Aluno não encontrado!')

    else:
        print(f'Notas de {boletim[aluno][0]} são {notas[aluno]}')
        print('=' * 35)
