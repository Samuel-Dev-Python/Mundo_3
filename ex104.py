def leiaInt(msg):
    ok = False
    valor = 0
    while True:
        num = str(input(f'{msg}'))
        if num.isnumeric():
            valor = int(num)
            ok = True
        else:
            print('ERRO!, Digite um número inteiro')
        if ok:
            break
    return valor


n = leiaInt('Digite um número: ')
print(f'Você acabou de digitar o número {n}')
