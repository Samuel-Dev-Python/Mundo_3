import datetime


def voto(nascimento):
    idade = datetime.date.today().year - nascimento
    
    if idade >=18:
        return f'Com {idade} anos: VOTO OBRIGATÓRIO!'
    elif idade >= 16 and idade <= 17 or idade >= 65:
        return f'Com {idade} anos: VOTO OPCIONAL!'
    else:
        return f'Com {idade} anos: NÃO VOTA'

nascimento = int(input('Em que ano você nasceu: '))
print(voto(nascimento))
