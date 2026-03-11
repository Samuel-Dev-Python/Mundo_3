palavras = ('peixe', 'bola', 'mosca', 'programador')

for letras in range(len(palavras)):
    print(f'Na palavra {palavras[letras]} temos as vogais ', end='')
    for vogal in palavras[letras]:
        if vogal in 'aeiou':
                print(vogal, end=' ')
    print()
        
