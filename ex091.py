from random import randint
import time
i = 1
sorteio = {'jogador1': randint(1, 6), 'jogador2': randint(1, 6),
            'jogador3': randint(1, 6),'jogador4': randint(1, 6) }

for k, v in sorteio.items():
    print(f'{k} tirou {v} no dado')
    time.sleep(1)

print('== RANKING DOS JOGADORES ==')
ordenado = dict(sorted(sorteio.items(), key=lambda item: item[1], reverse=True))
for k, v in ordenado.items():
    print(f'{i}° lugar: {k} com {v}')
    i += 1

