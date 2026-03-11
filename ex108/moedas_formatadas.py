def formatacao_moedas(preco, moeda='R$'):
    return f'{moeda}{preco:.2f}'.replace('.', ',')


def aumentar(preco=0):
    aumento = preco + (preco * 0.1)
    return aumento


def diminuir(preco=0):
    decrecimo = preco - (preco * 0.1)
    return decrecimo


def dobro(preco=0):
    dobro = preco * 2
    return dobro


def metade(preco=0):
    metade = preco / 2
    return metade

