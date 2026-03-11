tabela = {}
gols = []
tabela['nome'] = str(input('Nome do jogador: '))
jogos = int(input(f'Quantas partidas {tabela['nome']} jogou: '))

for partidas in range(jogos):
    gols.append(int(input(f'Qunatos gols na partida {partidas}: ')))
    tabela['gols'] = gols[:]
    tabela['total'] = sum(gols)    

print('=-' * 20)
print(tabela)
print('=-' * 20)

for k, v in tabela.items():
    print(f'O campo {k} tem o valor {v}')
print('=-' * 20)

print(f'O jogador {tabela["nome"]} jogou {jogos} partidas')
for i, v in enumerate(gols):
    print(f' => Na partida {i}, fez {v} gols')
print(f'Foi um total de {tabela['total']} de gols')
