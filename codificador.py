'''dados = {
    'nome': 'Alfabeto padrão',
    'alfabeto_padrao': ['a', 'b', 'c'],
    'alfabeto_codificado': ['x12', 'k34', 'p56'],
    'tamanho_codigo': 3
}'''

def codificar_mensagem(mensagem, dados):
    # Validação do tipo da mensagem
    if not isinstance(mensagem, str):
        raise TypeError('A mensagem deve ser uma string.')
    
    # Recuperação do alfabeto padrão
    alfabeto_padrao = dados['alfabeto_padrao']

    # Recuperação do alfabeto codificado
    alfabeto_codificado = dados['alfabeto_codificado']

    # Inicialização da mensagem codificada
    mensagem_codificada = ''

    # Codificação da mensagem
    for letra in mensagem:
        if letra not in alfabeto_padrao:
            raise ValueError(f'Caractere desconhecido: {letra}')
            
        indice = alfabeto_padrao.index(letra)
        codigo = alfabeto_codificado[indice]
        mensagem_codificada += codigo
        
        '''if letra in alfabeto_padrao:
            indice = alfabeto_padrao.index(letra)
            codigo = alfabeto_codificado[indice]
            mensagem_codificada += codigo
        else:
            raise ValueError(f'Caractere desconhecido: {letra}')'''
            
    # Retorno da mensagem codificada
    return mensagem_codificada

def decodificar_mensagem(mensagem, dados):
    # Validação do tipo da mensagem
    if not isinstance(mensagem, str):
        raise TypeError('A mensagem deve ser uma string.')

    # Dados
    alfabeto_padrao        = dados['alfabeto_padrao']
    tamanho_codigo         = dados['tamanho_codigo']
    alfabeto_codificado    = dados['alfabeto_codificado']

    # Validação do comprimento da mensagem
    if len(mensagem) % tamanho_codigo != 0:
        raise ValueError('Comprimento inválido da mensagem.')
    
    mensagem_descodificada = ''

    for i in range(0, len(mensagem), tamanho_codigo):
        codigo = mensagem[i:i + tamanho_codigo]

        if codigo in alfabeto_codificado:
            indice = alfabeto_codificado.index(codigo)
            letra  = alfabeto_padrao[indice]
            mensagem_descodificada += letra

        else:
            raise ValueError(f'Código desconhecido: {codigo}')

    return mensagem_descodificada
        

if __name__ == '__main__':
    dados = {
        'alfabeto_padrao': ['a', 'b', 'c'],
        'alfabeto_codificado': ['x12', 'k34', 'p56'],
        'tamanho_codigo': 3
    }

    mensagem = 'abcabc'

    mensagem_codificada = codificar_mensagem(mensagem, dados)

    mensagem_decodificada = decodificar_mensagem(
        mensagem_codificada, dados
    )

    print(f'Original: {mensagem}')
    print(f'Codificada: {mensagem_codificada}')
    print(f'Decodificada: {mensagem_decodificada}')
    print(f'Reversibilidade: {mensagem == mensagem_decodificada}')