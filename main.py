alfabeto_padrao     = [
    'a', 'b', 'c', 'd', 'e',
    'f', 'g', 'h', 'i', ' '
]

alfabeto_codificado = [
    'x12', 'k34', 'p56', 'm78', 'z90', 
    'r23', 't45', 'n67', 'j89', 'z20'
]   

'''A relação entre as duas listas ocorre pelo índice, portanto: 
print(alfabeto_padrao[2])      # c
print(alfabeto_codificado[2])  # p56'''

mensagem_codificada = ''
mensagem_valida     = True

# Validação alfabetos
if len(alfabeto_padrao) == len(alfabeto_codificado):

    mensagem_usuario = input('Dígite o que deseja codificar: ')

    # Codificação da mensagem
    for letra in mensagem_usuario:
        if letra in alfabeto_padrao:
            indice = alfabeto_padrao.index(letra)
            # print(indice, end='')
            codigo = alfabeto_codificado[indice]
            mensagem_codificada += codigo
        else:
            print(f'Caractere desconhecido: {letra}')
            mensagem_valida = False
            break

    # Exibe Resultados
    if mensagem_valida:
        print(f'Mensagem codificada: {mensagem_codificada}')

else:
    print('Erro: alfabeto com tamanhos incompátiveis.')