import datetime
clt = {}

clt['nome'] = str(input('Nome: '))
nascimento = int(input('Ano de nascimento '))
clt['idade'] = datetime.date.today().year - nascimento
clt['ctps'] = int(input('Carteira de trabalho (0 não tem): '))

if clt['ctps'] != 0:
    clt['contratacao'] = int(input('Ano de contratação: '))
    clt['salario'] = float(input('Salário: R$'))
    clt['aposentadoria'] = (clt['contratacao'] + 20) - nascimento

for k, v in clt.items():
    print(f' - {k} tem o valor {v}')
