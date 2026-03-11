materiais = ('caderno', 11.99,
             'mochila', 34.55,
             'lapiz', 2.15)

print('=' * 30)
print(f'{"LISTAGEM DE MATERIAIS":^30}')
print('=' * 30)

for produtos in range(len(materiais)):
    if produtos % 2 == 0:
        print(f'{materiais[produtos]:.<30}', end='.')
    else:
        print(f'R${materiais[produtos]:>4.2f}')  
print('=' * 30)
