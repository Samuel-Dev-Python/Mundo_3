from random import randint


def sortear(num):
    numeros = []
    for i in range(num):
        numeros.append(randint(1, 10))
    print('Os valores sorteados foram ',*numeros)
    return numeros

def somaPar(*lista):
    soma = 0
    for i in range(len(lista)):
        if lista[i] % 2 == 0:
            soma += lista[i]
    print(f'A soma de todos os números pares é {soma}')



numeros = sortear(5)
somaPar(*numeros)