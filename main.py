import json
from armazenamento import (
    criar_alfabeto,
    listar_alfabetos,
    selecionar_alfabeto
)
from configuracao import (
    obter_alfabeto_ativo,
    definir_alfabeto_ativo
)
from codificador import (
    codificar_mensagem,
    decodificar_mensagem
)


def inicializar_alfabeto_ativo():

    try:
        alfabeto_ativo = obter_alfabeto_ativo()
        # Retorna: 
        #    {
        #    'caminho': caminho,
        #    'dados': dados
        #    }

        # Verificação da ausência de alfabeto ativo
        if alfabeto_ativo is None:
            print('Nenhum alfabeto ativo selecionado.')
            return None

        return alfabeto_ativo

    except json.JSONDecodeError:
        print('Erro: o arquivo JSON está corrompido ou malformado.')
        return None

    except UnicodeDecodeError:
        print('Erro: codificação inválida do arquivo.')
        return None

    except OSError as erro:
        print(f'Erro ao acessar o arquivo: {erro}')
        return None

    except (ValueError, TypeError) as erro:
        print(f'Erro na validação dos dados: {erro}')
        return None
    
def exibir_alfabetos(validos, invalidos):
    print('\nALFABETOS VÁLIDOS')

    if not validos:
        print('Nenhum alfabeto válido encontrado.')

    for indice, alfabeto in enumerate(validos, start=1):
        nome = alfabeto['dados']['nome']
        arquivo = alfabeto['caminho'].name

        print(f'[{indice}] {nome} | {arquivo}')

    print('\nALFABETOS INVÁLIDOS')

    if not invalidos:
        print('Nenhum alfabeto inválido encontrado.')

    for alfabeto in invalidos:
        print(alfabeto['caminho'].name)
        print(alfabeto['erro'])

def exibir_menu(alfabeto_ativo):
    # Exibir o cabeçalho da aplicação
    print('OBSCURA')
    print('Laboratório de codificação por substituição')

    # Verificar a disponibilidade do alfabeto ativo
    if alfabeto_ativo is None:
        print('Nenhum alfabeto ativo.') 
        status = ' [INDISPONÍVEL]' 
    else:
        nome = alfabeto_ativo['dados']['nome']
        print(f'Alfabeto ativo: {nome}')
        status = '' 
    # Menu

    print(f'1 - CODIFICAR{status}')
    print(f'2 - DECODIFICAR{status}')
    print( '3 - CRIAR ALFABETO')
    print( '4 - LISTAR ALFABETOS')
    print( '5 - SELECIONAR ALFABETO ATIVO')
    print(f'6 - VISUALIZAR ALFABETO ATIVO{status}')
    print( '0 - SAIR')


def main():
    alfabeto_ativo = inicializar_alfabeto_ativo()

    while True:

        exibir_menu(alfabeto_ativo)

        escolha_usuario = input('O que deseja? ').strip()

        if alfabeto_ativo is None and escolha_usuario in ('1', '2', '6'):
            print('Erro: nenhum alfabeto ativo selecionado.')
            continue

        # 1- Codificação
        elif escolha_usuario   == '1':
            mensagem_usuario = input('Dígite o que deseja codificar: ')

            try:    
                mensagem_codificada = codificar_mensagem(
                    mensagem_usuario,
                    alfabeto_ativo['dados']
                )
            except (ValueError, TypeError) as erro:
                print(f'Erro na codificação: {erro}')
            else:
                print(f'Mensagem codificada: {mensagem_codificada}')

        # 2 - Descodificação
        elif escolha_usuario == '2':
            mensagem_usuario = input('Dígite a mensagem codificada: ')
            try:    
                mensagem_descodificada = decodificar_mensagem(
                    mensagem_usuario,
                    alfabeto_ativo['dados']
                )
            except (ValueError, TypeError) as erro:
                print(f'Erro na descodificação: {erro}')
            else:
                print(f'Mensagem descodificada: {mensagem_descodificada}')

        # 3 - Criar novo alfabeto
        elif escolha_usuario   == '3':
            nome = input('Digite o nome do novo alfabeto: ')

            try:
                novo_alfabeto = criar_alfabeto(nome)
            except (ValueError, TypeError, OSError) as erro:
                print(f'Erro ao criar alfabeto: {erro}')
            else:
                nome = novo_alfabeto['nome']
                print(f'Alfabeto {nome} criado com sucesso!')

        # 4- Listar Alfabetos
        elif escolha_usuario   == '4':
            validos, invalidos = listar_alfabetos()
            exibir_alfabetos(validos, invalidos)

        # 5 - Selecionar alfabeto ativo
        elif escolha_usuario   == '5':
            
            validos, invalidos = listar_alfabetos()
            exibir_alfabetos(validos, invalidos)
            
            selecionado = selecionar_alfabeto(validos)

            if selecionado is None:
                continue
            
            try:
                definir_alfabeto_ativo(selecionado['caminho'])

            except (ValueError, TypeError, OSError) as erro:
                print(f'Erro ao definir alfabeto ativo: {erro}')

            else:
                alfabeto_ativo = selecionado
                nome = selecionado['dados']['nome']
                print(f'Alfabeto {nome} selecionado!')

        # 6 - Visualizar alfabeto ativo
        elif escolha_usuario   == '6':
            dados = alfabeto_ativo['dados']

            nome = dados['nome']
            alfabeto_padrao = dados['alfabeto_padrao']
            alfabeto_codificado = dados['alfabeto_codificado']
            tamanho_codigo = dados['tamanho_codigo']

            print('\n========== ALFABETO ATIVO ==========')
            print(f'Nome: {nome}')
            print(f'Caracteres suportados {len(alfabeto_padrao)}')
            print(f'Tamanho dos códigos: {tamanho_codigo}')
            
            for letra, codigo in zip(alfabeto_padrao, alfabeto_codificado):
                print(f'{letra!r:15}{codigo}')


        elif escolha_usuario == '0':
            print('Programa encerrado.')
            break
        else:
            print('Opção inválida.')

if __name__ == '__main__':
    main()