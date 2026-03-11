import moedas_formatadas

valor = float(input('Digite o preço: R$'))
print(f'O valor {moedas_formatadas.formatacao_moedas(valor)} com aumento de 10% é {moedas_formatadas.aumentar(valor, formatacao=True)}')
print(f'O valor {moedas_formatadas.formatacao_moedas(valor)} com decrescimo de 10% é {moedas_formatadas.diminuir(valor, formatacao=True)}')
print(f'A metade de {moedas_formatadas.formatacao_moedas(valor)} é {moedas_formatadas.dobro(valor, formatacao=True)}')
print(f'O dobro de {moedas_formatadas.formatacao_moedas(valor)} é {moedas_formatadas.dobro(valor, formatacao=True)}')
