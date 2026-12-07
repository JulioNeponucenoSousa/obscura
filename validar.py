def validar_alfabeto(alfabeto_padrao, alfabeto_codificado, tamanho_codigo):
    # Valida a estrutura e a integridade dos alfabetos

    # Validação dos Tipos
    # isinstance recebe apenas (objeto, tipo)
    if not isinstance(alfabeto_padrao, list) or not isinstance(alfabeto_codificado, list  ):
        raise TypeError('Ambos os alfabetos devem ser listas.')

    # Validação de alfabetos vazios
    if not alfabeto_padrao or not alfabeto_codificado:
        raise ValueError('Os alfabetos não podem estar vazios.')

    # Validação dos tamanhos
    if len(alfabeto_padrao) != len(alfabeto_codificado):
    # Se a quantidade de itens de alfabeto_padrao for diferente de alfabeto_codificado:

        # Mostra o erro  'Alfabetos com tamanhos incompatíveis'
        raise ValueError('Alfabetos com tamanhos incompatíveis.')

    # Validação do tipo do tamanho do codigo
    if type(tamanho_codigo) is not int:
    # Se type(tamanho_codigo) não for int:
        raise TypeError('O tamanho do código deve ser um número inteiro.')

    # Validação do valor
    if tamanho_codigo <= 0:
        raise ValueError('O tamanho do código deve ser maior que zero.')

    for caractere in alfabeto_padrao:
        if not isinstance(caractere, str):
            raise TypeError('Todos os caracteres precisam ser strings.')
        
        if len(caractere) != 1:
            raise ValueError('Caractere com comprimento inválido.')
        
    for codigo in alfabeto_codificado:
        if not isinstance(codigo, str):
            raise TypeError('Todos os códigos precisam ser strings.')

        if len(codigo) != tamanho_codigo:
            raise ValueError('Código com comprimento inválido.')

    if len(set(alfabeto_codificado)) != len(alfabeto_codificado):
        raise ValueError('Existem códigos duplicados.')
    
    if len(set(alfabeto_padrao)) != len(alfabeto_padrao):
        raise ValueError('Existem caracteres duplicados.')
    
'''if __name__ == '__main__':
    validar_alfabeto(
        ['abc', 'der', 'ghi'],
        ['x12', 'k34', 'p56'],
        3
    )

    print('Alfabeto válido!')'''

if __name__ == '__main__':
    validar_alfabeto(
        ['a', 'b', 'c'],
        ['x12', 'k34', 'p56'],
        3
    )

    print('Alfabeto válido!')