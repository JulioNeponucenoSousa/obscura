import string
import random
from obscura.validar import validar_alfabeto

CARACTERES_ADICIONAIS = ' áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ'
TAMANHO_CODIGO = 3

def gerar_alfabeto():
    # Gera, valida e retorna um alfabeto de substituição aleatório.
    alfabeto_padrao =  list(
        string.ascii_letters
        + string.digits
        + string.punctuation
        + CARACTERES_ADICIONAIS
    )

    alfabeto_codificado = []

    # Validação da capacidade de geração
    capacidade_maxima = len(string.ascii_lowercase) * len(string.digits) ** 2

    if len(alfabeto_padrao) > capacidade_maxima:
        raise ValueError('Quantidade de caracteres superior a capacidade de geração.')

    # Validação dos caracteres originais
    if len(set(alfabeto_padrao)) != len(alfabeto_padrao):
        raise ValueError('O alfabeto padrão possui caracteres duplicados.')

    # Geração dos códigos
    while len(alfabeto_codificado) < len(alfabeto_padrao):
        letra  = random.choice(string.ascii_lowercase)
        numero = random.choice(string.digits) + random.choice(string.digits)
        codigo = f'{letra}{numero}'

        if codigo not in alfabeto_codificado:
            alfabeto_codificado.append(codigo)
            
    # Validação do alfabeto gerado
    validar_alfabeto(
        alfabeto_padrao,
        alfabeto_codificado,
        TAMANHO_CODIGO
    )

    return alfabeto_padrao, alfabeto_codificado, TAMANHO_CODIGO 

if __name__ == '__main__':
    alfabeto_padrao, alfabeto_codificado, TAMANHO_CODIGO = gerar_alfabeto()

    print('Alfabeto gerado com sucesso!')
    print(f'Caracteres suportados: {len(alfabeto_padrao)}')
    print(f'Códigos gerados: {len(alfabeto_codificado)}')
    print('Todas as validações foram concluídas com sucesso.')

    print('\nALFABETO GERADO')

    for i in range(len(alfabeto_padrao)):
        print(f'{alfabeto_padrao[i]!r} -> {alfabeto_codificado[i]}')