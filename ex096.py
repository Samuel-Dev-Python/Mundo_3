def area(larg, comp):
    soma = larg * comp
    print(f'A área de um terreno {larg} X {comp} é {soma}m²')


larg = float(input('LARGURA: '))
comp = float(input('COMPRIMENTO: '))
area(larg, comp)
