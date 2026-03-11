expressoes = list()

ex = str(input('Expressão: '))
for simb in ex:
    if simb == '(':
        expressoes.append('(')
    elif simb == ')':
        if len(expressoes) > 0:
            expressoes.pop()
        else:
            expressoes.append(')')
            break
if len(expressoes) == 0:
    print('Sua expressão é valida')
else:
    print('Sua expressão náo é valida')
