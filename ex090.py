dados_alunos = {}

dados_alunos['nome'] = str(input('Nome: '))
dados_alunos['media'] = float(input(f'Média de {dados_alunos["nome"]}: '))

if dados_alunos['media'] >= 7:
    dados_alunos['situacao'] = 'Aprovado'

elif 5 <= dados_alunos['media'] < 7:
    dados_alunos['situacao'] = 'Recuperação'

else:
    dados_alunos['situacao'] = 'Reprovado'

print('=' * 35)
for k, v in dados_alunos.items():
    print(f'{k} é igual a {v}')
