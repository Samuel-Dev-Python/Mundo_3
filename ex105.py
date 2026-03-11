def notas(*valores, sit=False):
    maior = menor = 0
    notas = {}
    notas['total'] = sum(valores)
    notas['media'] = notas['total'] / len(valores)

    for i in range(len(valores)):
        if i == 0:
            maior = valores[i]
            menor = valores[i]

        else:
            if valores[i] > maior:
                maior = valores[i]
                notas['maior'] = maior

            if valores[i] < menor:
                menor = valores[i]
                notas['menor'] = menor

    if sit:
        if notas['media'] <= 4:
            notas['situacao'] = 'RUIM'

        elif 4 <= notas['media'] <= 6:
            notas['situacao'] = 'RAZOÁVEL'

        else:
            notas['situacao'] = 'BOA'

    return notas

 
resp = notas(5.5, 4, 1.1, sit=True)
print(resp)
