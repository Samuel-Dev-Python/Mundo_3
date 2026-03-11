def formatacao_moedas(preco, moeda='R$'):
    return f'{moeda}{preco:.2f}'.replace('.', ',')


def aumentar(preco=0, taxa=0, formatacao=False):
    aumento = preco + (preco * taxa/100)
    return aumento if formatacao is False else formatacao_moedas(aumento)


def diminuir(preco=0, taxa=0, formatacao=False):
    decrecimo = preco - (preco * taxa/100)
    return decrecimo if formatacao is False else formatacao_moedas(decrecimo)


def dobro(preco=0, formatacao=False):
    dobro = preco * 2
    return dobro if formatacao is False else formatacao_moedas(dobro)


def metade(preco=0, formatacao=False):
    metade = preco / 2
    return metade if formatacao is False else formatacao_moedas(metade)


def resumo(preco=0, aumento=10, reducao=5):
    print('-' * 35)
    print('RESUMO DO VALOR'.center(35))
    print('-' * 35)
    print(f'Preço analisado:  \t{formatacao_moedas(preco)}')
    print(f'Dobro do preço:    \t{dobro(preco, True)}')
    print(f'Metade do preço:    \t{metade(preco, True)}')
    print(f'{aumento}% de aumento:    \t{aumentar(preco, aumento, True)}')
    print(f'{reducao}% de redução:  \t{diminuir(preco, reducao, True)}')
    print('-' * 35)
    
