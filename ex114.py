import requests
from requests.exceptions import HTTPError

def acesso(url):
    try:
        resposta = requests.get(url)
        
    except requests.exceptions.ConnectionError:
        print(f'Não foi acessado')
    else:
        print('sucesso')

        
site = acesso('https://www.pudim.com.br/??')