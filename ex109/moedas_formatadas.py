def formatacao_moedas(preco, moeda='R$'):
    return f'{moeda}{preco:.2f}'.replace('.', ',')


def aumentar(preco=0, formatacao=False):
    aumento = preco + (preco * 0.1)
    return aumento if formatacao is False else formatacao_moedas(aumento)


def diminuir(preco=0, formatacao=False):
    decrecimo = preco - (preco * 0.1)
    return decrecimo if formatacao is False else formatacao_moedas(decrecimo)


def dobro(preco=0, formatacao=False):
    dobro = preco * 2
    return dobro if formatacao is False else formatacao_moedas(dobro)


def metade(preco=0, formatacao=False):
    metade = preco / 2
    return metade if formatacao is False else formatacao_moedas(metade)

