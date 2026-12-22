import json
from .armazenamento import (
    criar_alfabeto,
    listar_alfabetos,
    selecionar_alfabeto,
    renomear_alfabeto,
    duplicar_alfabeto,
    excluir_alfabeto,
    exportar_alfabeto,
    importar_alfabeto
)
from .configuracao import (
    obter_alfabeto_ativo,
    definir_alfabeto_ativo,
    desativar_alfabeto
)
from .codificador import (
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
    print( '3 - GERENCIAR ALFABETOS')
    print( '4 - LISTAR ALFABETOS')
    print( '5 - SELECIONAR ALFABETO ATIVO')
    print(f'6 - VISUALIZAR ALFABETO ATIVO{status}')
    print( '0 - SAIR')

# Responsável por interagir com o usuário
def solicitar_alfabeto():

    validos, invalidos = listar_alfabetos()
    exibir_alfabetos(validos, invalidos)

    if not validos:
        return None
    
    try:
        escolha = int(input('\nSelecione um alfabeto: '))

    except ValueError:
        print('Entrada inválida. Digite um número inteiro.')
        return None

    try:
        selecionado = selecionar_alfabeto(validos, escolha)

    except (ValueError, TypeError, OSError) as erro:
        print(f'Erro ao selecionar o alfabeto: {erro}')
        return None

    nome = selecionado['dados']['nome']
    print(f"Alfabeto '{nome}' selecionado com sucesso!")

    return selecionado



def menu_gerenciamento_alfabetos(alfabeto_ativo):

    while True:
        print('\n GERENCIAMENTO DE ALFABETOS ')
        print('1 - Criar alfabeto')
        print('2 - Listar alfabetos')
        print('3 - Renomear alfabeto')
        print('4 - Duplicar alfabeto')
        print('5 - Excluir alfabeto')
        print('6 - Exportar alfabeto')
        print('7 - Importar alfabeto')
        print('0 - Voltar')

        escolha = input('O que deseja? ').strip()

        # 1 - Criar alfabeto
        if escolha == '1':
            nome = input('Digite o nome do novo alfabeto: ')

            try:
                novo_alfabeto = criar_alfabeto(nome)

            except (ValueError, TypeError, OSError) as erro:
                print(f'Erro ao criar alfabeto: {erro}')

            else:
                print(f"Alfabeto {novo_alfabeto['nome']} criado com sucesso!")

        # 2 - Listar alfabetos
        elif escolha == '2':
            validos, invalidos = listar_alfabetos()
            exibir_alfabetos(validos, invalidos)

        # 3 - Renomear alfabeto
        elif escolha == '3':
            selecionado = solicitar_alfabeto()

            if selecionado is None:
                continue

            novo_nome = input('Dígite o novo nome: ')

            try:   
                novo_alfabeto = renomear_alfabeto(
                    selecionado['caminho'],
                    novo_nome
                )

            except (ValueError, TypeError, OSError) as erro:
                print(f'Erro ao renomear alfabeto {erro}')

            else:
                # Atualização do alfabeto ativo em memoria
                if (
                    alfabeto_ativo is not None
                    and alfabeto_ativo['caminho'].resolve()
                    == selecionado['caminho'].resolve()
                ):
                    alfabeto_ativo['dados'] = novo_alfabeto

                print(f"Alfabeto '{novo_alfabeto['nome']}' renomeado com sucesso!")

        # 4 - Duplicar alfabeto
        elif escolha == '4':
            selecionado = solicitar_alfabeto()

            if selecionado is None:
                continue

            novo_nome = input('Digite o nome da cópia: ')

            try:
                novo_alfabeto = duplicar_alfabeto(
                    selecionado['caminho'],
                    novo_nome
                )
            except (ValueError, TypeError, OSError) as erro:
                print(f'Erro ao duplicar alfabeto: {erro}')

            else:
                print(f"Alfabeto '{novo_alfabeto['nome']}' criado por duplicação!")


        # 5 - EXCLUIR ALFABETO
        elif escolha == '5':
            selecionado = solicitar_alfabeto()

            if selecionado is None:
                continue

            nome    = selecionado['dados']['nome']
            caminho = selecionado['caminho']

            confirmacao = input(f"Deseja excluir permanentemente '{nome}'? [S/N]: ").strip().upper()

            if confirmacao != 'S':
                print('Exclusão cancelada.')
                continue

            desativado = False

            try:
                if (
                    alfabeto_ativo is not None
                    and alfabeto_ativo['caminho'].resolve()
                    == caminho.resolve()
                ):
                    desativar_alfabeto()
                    alfabeto_ativo = None
                    desativado = True

                excluir_alfabeto(caminho)

            except (ValueError, TypeError, OSError) as erro:
                print(f'Erro ao excluir alfabeto: {erro}')

                if desativado:
                    try:
                        definir_alfabeto_ativo(caminho)

                    except (ValueError, TypeError, OSError) as erro_restauracao:
                        print(f'Erro ao restaurar alfabeto: {erro_restauracao}')

                    else:
                        alfabeto_ativo = selecionado
                        print('Alfabeto ativo restaurado com sucesso.')
                        
                else:
                    print(f"Alfabeto '{nome}' excluído com sucesso!")


        # 6 - Exportar alfabeto
        elif escolha == '6':

            selecionado = solicitar_alfabeto()

            if selecionado is None:
                continue

            destino = input('Digite o caminho de destino do arquivo JSON: ').strip()

            try:
                caminho_exportado = exportar_alfabeto(
                    selecionado['caminho'],
                    destino
                )

            except (ValueError, TypeError, OSError) as erro:
                print(f'Erro ao exportar alfabeto: {erro}')

            else:
                print('Alfabeto exportado com sucesso!')
                print(f'Destino: {caminho_exportado}')

        # 7 - Importar alfabeto
        elif escolha == '7':
            origem = input('Digite o caminho do arquivo JSON: ').strip()

            try:
                novo_alfabeto = importar_alfabeto(origem)

            except (ValueError, TypeError, OSError) as erro:
                print(f'Erro ao importar alfabeto: {erro}')

            else:
                print(f"Alfabeto '{novo_alfabeto['nome']}' importado com sucesso!")
            
        # 0 - Retornar ao menu principal
        elif escolha == '0':
            return alfabeto_ativo
        # Tratamento de opção inválida
        else:
            print('Valor inválido.')
            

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

        # 3 - Gerenciar alfabetos
        elif escolha_usuario   == '3':
            alfabeto_ativo = menu_gerenciamento_alfabetos(alfabeto_ativo)
            
        # 4- Listar Alfabetos
        elif escolha_usuario   == '4':
            validos, invalidos = listar_alfabetos()
            exibir_alfabetos(validos, invalidos)

        # 5 - Selecionar alfabeto ativo
        elif escolha_usuario   == '5':
            # alfabeto_ativo = menu_gerenciamento_alfabetos(alfabeto_ativo)

            selecionado = solicitar_alfabeto()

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


