import json
from armazenamento import obter_alfabeto

'''alfabeto_padrao     = [
    'a', 'b', 'c', 'd', 'e',
    'f', 'g', 'h', 'i', ' '
]

alfabeto_codificado = [
    'x12', 'k34', 'p56', 'm78', 'z90', 
    'r23', 't45', 'n67', 'j89', 'z20'
]   '''

'''A relação entre as duas listas ocorre pelo índice, portanto: 
print(alfabeto_padrao[2])      # c
print(alfabeto_codificado[2])  # p56'''

try:
    dados = obter_alfabeto()

    alfabeto_padrao     = dados['alfabeto_padrao']
    alfabeto_codificado = dados['alfabeto_codificado']
    tamanho_codigo      = dados['tamanho_codigo']

except json.JSONDecodeError:
    print('Erro: o arquivo JSON está corrompido ou malformado.')
    raise SystemExit(1)

except UnicodeDecodeError:
    print('Erro: codificação inválida do arquivo.')
    raise SystemExit(1)

except OSError as erro:
    print(f'Erro ao acessar o arquivo: {erro}')
    raise SystemExit(1)

except (ValueError, TypeError) as erro:
    print(f'Erro na validação dos dados: {erro}')
    raise SystemExit(1)

while True:

    # Inicialização das variáveis
    mensagem_codificada = ''
    mensagem_valida     = True

    # Menu
    print('1 - CODIFICAR')
    print('2 - DESCODIFICAR')
    print('0 - SAIR')

    escolha_usuario = input('O que deseja? ').strip()

    if escolha_usuario == '1':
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

    # Decodificação
    elif escolha_usuario == '2':
        mensagem_usuario = input('Dígite a mensagem codificada: ')
        mensagem_descodificada = ''

        if len(mensagem_usuario) % tamanho_codigo != 0:
            print('Erro: comprimento inválido da mensagem.')
            continue

        for i in range(0, len(mensagem_usuario), tamanho_codigo):
            codigo = mensagem_usuario[i:i + tamanho_codigo]
            if codigo in alfabeto_codificado:
                indice = alfabeto_codificado.index(codigo)
                letra  = alfabeto_padrao[indice]
                mensagem_descodificada += letra
            else:
                print(f'Código desconhecido: {codigo}')
                mensagem_valida = False
                break

        # Exibe Resultados
        if mensagem_valida:
            print(f'Mensagem descodificada: {mensagem_descodificada}')

    elif escolha_usuario == '0':
        print('Programa encerrado.')
        break
    else:
        print('Opção inválida.')

'''# Validação alfabetos
if len(alfabeto_padrao) == len(alfabeto_codificado):
    # Laço principal
    while True:

        # Inicialização das variáveis
        mensagem_codificada = ''
        mensagem_valida     = True

        # Menu
        print('1 - CODIFICAR')
        print('2 - DESCODIFICAR')
        print('0 - SAIR')
        
        escolha_usuario = input('O que deseja? ').strip()

        if escolha_usuario == '1':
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

        # Decodificação
        elif escolha_usuario == '2':
                mensagem_usuario = input('Dígite a mensagem codificada: ')
                mensagem_descodificada = ''

                if len(mensagem_usuario) % tamanho_codigo != 0:
                    print('Erro: comprimento inválido da mensagem.')
                    continue

                for i in range(0, len(mensagem_usuario), tamanho_codigo):
                    codigo = mensagem_usuario[i:i + tamanho_codigo]
                    if codigo in alfabeto_codificado:
                        indice = alfabeto_codificado.index(codigo)
                        letra  = alfabeto_padrao[indice]
                        mensagem_descodificada += letra
                    else:
                        print(f'Código desconhecido: {codigo}')
                        mensagem_valida = False
                        break

                        # Exibe Resultados
                if mensagem_valida:
                    print(f'Mensagem descodificada: {mensagem_descodificada}')

        elif escolha_usuario == '0':
            print('Programa encerrado.')
            break
        else:
            print('Opção inválida.')

else:
    print('Erro: comprimento inválido')
'''