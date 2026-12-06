import string
import random

caracteres_adicionais = ' áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ'
tamanho_codigo = 3

alfabeto_padrao =  list(
    string.ascii_letters
    + string.digits
    + string.punctuation
    + caracteres_adicionais
)

alfabeto_codificado = []

# Validação da capacidade de geração
capacidade_maxima = len(string.ascii_lowercase) * len(string.digits) ** 2

if len(alfabeto_padrao) > capacidade_maxima:
    raise ValueError('Quantidade de caracteres superior a capacidade de geração.')

# Validação dos caracteres originais
if len(set(alfabeto_padrao)) != len(alfabeto_padrao):
    raise ValueError('O alfabeto padrão possui caracteres duplicados.')

while len(alfabeto_codificado) < len(alfabeto_padrao):
    letra  = random.choice(string.ascii_lowercase)
    numero = random.choice(string.digits) + random.choice(string.digits)
    codigo = f'{letra}{numero}'

    if codigo not in alfabeto_codificado:
        alfabeto_codificado.append(codigo)

tamanhos_validos = len(alfabeto_padrao)          == len(alfabeto_codificado)
codigos_unicos   = len(set(alfabeto_codificado)) == len(alfabeto_codificado)
caracteres_unicos = len(set(alfabeto_padrao))    == len(alfabeto_padrao)

comprimentos_validos = all(
    len(codigo) == tamanho_codigo
    for codigo  in alfabeto_codificado
)

if not tamanhos_validos:
    raise ValueError('Alfabetos com tamanhos incompativeis.')

if not codigos_unicos:
    raise ValueError('Existem códigos duplicados.')

if not caracteres_unicos:
    raise ValueError('Existem caracteres duplicados.')

if not comprimentos_validos:
    raise ValueError('Existem códigos com comprimento inválido.')

if __name__ == '__main__':
    print('Alfabeto gerado com sucesso!')
    print(f'Caracteres suportados: {len(alfabeto_padrao)}')
    print(f'Códigos gerados: {len(alfabeto_codificado)}')
    print(f'Capacidade máxima: {capacidade_maxima}')

    print('\nVALIDAÇÕES')
    print(f'Tamanhos válidos: {tamanhos_validos}')
    print(f'Códigos únicos: {codigos_unicos}')
    print(f'Caracteres únicos: {caracteres_unicos}')
    print(f'Comprimentos válidos: {comprimentos_validos}')
    
    print('\nALFABETO GERADO')

    for i in range(len(alfabeto_padrao)):
        print(f'{alfabeto_padrao[i]!r} -> {alfabeto_codificado[i]}')