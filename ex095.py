tabela = {}
lista_tot = []
gols = []

while True:
    tabela.clear()
    tabela['nome'] = str(input('Nome do jogador: '))
    jogos = int(input(f'Quantas partidas {tabela['nome']} jogou: '))

    for partidas in range(jogos):
        gols.append(int(input(f'Qunatos gols na partida {partidas}: ')))
        tabela['gols'] = gols[:]
        tabela['total'] = sum(gols)
    gols.clear()
    lista_tot.append(tabela.copy())
    op = ' '  
    while op not in 'SN':
        op = str(input('Continuar [S/N]: ')).strip().upper()[0]

        if op not in 'SN':
            print('Erro!, Digite somente S ou N!')

    if op == 'N':
        break

print('=-' * 30)
print('cod ', end='')
for i in tabela.keys():
    print(f'{i:<15}', end='')
print()
print('-' * 40)

for k, v in enumerate(lista_tot):
    print(f'{k:> 3} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print() 
    
while True:
    busca = int(input('Mostrar dados de qual jogador? (999 para parar)'))

    if busca == 999:
        break
    
    if busca > len(lista_tot):
        print('Erro!, Jogador não encontrado')
    else:
        print(f'LEVANTAMENTO DO JOGADOR {lista_tot[busca]['nome']}:')
        for i, g in enumerate(lista_tot[busca]['gols']):
            print(f'    No jogo {i} fez {g} gols')
