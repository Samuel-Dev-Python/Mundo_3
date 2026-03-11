def ficha(nome='', gols=0):
    if nome == '':
        nome = '<desconhecido>'

    return f'O jogador {nome} fez {gols} gol(s) no campeonato'


nome = str(input('Nome do jogador: ')).strip()
gols = str(input('Número de gols:')).strip()

if gols.isnumeric():
    gols =int(gols)
else:
    gols = 0
print(ficha(nome, gols))