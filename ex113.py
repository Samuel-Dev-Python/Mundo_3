def leiaInt(msg):

    while True:
        try:
            num = int(input(f'{msg}'))

        except (ValueError, TypeError):
            print('ERRO!, Digite um número inteiro')
            continue
        except KeyboardInterrupt:
            print('O programa foi parado no meios')
            return 0

        else:
            return num


def leiaFloat(msg):
    
    while True:
        try:
            num = str(input(f'{msg}')).replace(',', '.')
            float(num)

        except (ValueError, TypeError):
            print('ERRO!, Digite um número real')
            continue

        except KeyboardInterrupt:
            print('O programa foi parado no meios')
            return 0

        else:
            return num


i = leiaInt('Digite um número inteiro: ')
r = leiaFloat('Digite um número real: ')
print(f'O valor inteiro digitado foi {i} e o real {r}')
