def aumentar(preco):
    aumento = preco + (preco * 0.1)
    return f'O aumento de 10% é R${aumento}'


def diminuir(preco):
    decrecimo = preco - (preco * 0.1)
    return f'O decrecimo de 10% é R${decrecimo}'


def dobro(preco):
    dobro = preco * 2
    return f'O dobro de {preco} é R${dobro}'


def metade(preco):
    metade = preco / 2
    return f'A metade de {preco} é {metade}'

