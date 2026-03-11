import time
from .armazenamento import cadastro, mostrar_usuario


def menu():
    while True:
        print('=' * 40)
        print('MENU PRINCIPAL'.center(40))
        print('=' * 40)
        print('''
    2 - Cadastrar nova pessoa
    1 - Ver pessoas cadastradas
    3 - Sair do sistema
                ''')
        print('=' * 40)
        try:
            opc = int(input('... '))

        except (ValueError, TypeError):
            print('Escolha uma opção valida!')
            continue
        
        if opc == 1:
            while True:
                nome = input('Nome:')

                try:
                    idade = int(input('Idade:'))
                    cadastro(nome, idade)
                    break
                    
                except ValueError:
                    print('Escreva uma idade valida')
                    continue

        elif opc == 2:
            mostrar_usuario()

        elif opc == 3:
            for i in range(3):
                print('.', end='')
                time.sleep(1)
            print('\nTarefa finalizada!')
            break
        else:
            print('Escolha uma opção valida')

