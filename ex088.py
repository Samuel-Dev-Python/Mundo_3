import random
mega = []
jogos = int(input('Quantos jogos você quer sortear: '))

for i in range(jogos):
    mega = random.sample(range(1, 61), 6)
    print(f'Jogo {i + 1}: {mega}')
