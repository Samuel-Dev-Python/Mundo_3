import random
lista_num = tuple(random.randint(0, 10) for i in range(5))
sorted(lista_num)
print(f'O maior número é {lista_num[0]} e o menor é {lista_num[-1]}')
