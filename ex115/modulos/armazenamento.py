import csv


def cadastro(nome, idade):
    info = [nome, idade]
    with open('dados.csv', 'a', newline='') as arquivo:
        escritor = csv.writer(arquivo, delimiter=';')
        escritor.writerow(info)


def mostrar_usuario():
    with open('dados.csv', newline='') as arquivo:
        leitor = csv.reader(arquivo, delimiter=';', quotechar='|')
        for linha in leitor:
            print(";".join(linha))

