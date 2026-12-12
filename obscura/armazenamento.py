import json
import uuid
from pathlib import Path
from obscura.gerador import gerar_alfabeto
from obscura.validar import validar_alfabeto
from obscura.arquivos import atualizar_json

# Transformei de uma lista para tupla, o conteudo nao precisa ser alterado
CHAVES_OBRIGATORIAS = (
    'nome',
    'alfabeto_padrao',
    'alfabeto_codificado',
    'tamanho_codigo'
)

DIRETORIO_DADOS = Path(__file__).resolve().parent / 'dados'

CAMINHO = DIRETORIO_DADOS / 'alfabeto.json'


def validar_dados(dados):

    # Validação do tipo dos dados
    if not isinstance(dados, dict):
        raise TypeError('Os dados devem ser um dicionário.')

    # Validação das chaves obrigatórias
    for chave in CHAVES_OBRIGATORIAS:
        if chave not in dados:
            raise ValueError(f'Chave obrigatória ausente: {chave}')

    nome = dados['nome']

    # Validação do tipo do nome
    if not isinstance(nome, str):
        raise TypeError('O nome deve ser uma string')

    # Validação do conteúdo do nome
    if not nome.strip():
        raise ValueError('O nome não pode ser vazio.')

    # Validação da integridade dos alfabetos

    validar_alfabeto(
        dados['alfabeto_padrao'],
        dados['alfabeto_codificado'],
        dados['tamanho_codigo']
    )

# O parâmetro caminho=CAMINHO estabelece um valor padrão
def salvar_alfabeto(dados, caminho=CAMINHO):

    # Validação dos dados recebidos
    validar_dados(dados)

    # Garantir a existência do diretório
    caminho.parent.mkdir(parents=True, exist_ok=True)

    # Persistência dos dados em JSON
    # O 'x' cria e escreve em um arquivo novo, falha com FileExistsError
    with open(caminho, 'x', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)


def carregar_alfabeto(caminho=CAMINHO):

    # Leitura dos dados
    with open(caminho, 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    # Validação dos dados carregados
    validar_dados(dados)

    return dados


def obter_alfabeto():
    if CAMINHO.exists():
        return carregar_alfabeto()

    # Desempacotamento
    alfabeto_padrao, alfabeto_codificado, tamanho_codigo = gerar_alfabeto()

    dados = {
        'nome': 'Alfabeto padrão',
        'alfabeto_padrao': alfabeto_padrao,
        'alfabeto_codificado': alfabeto_codificado,
        'tamanho_codigo': tamanho_codigo
    }   
    
    salvar_alfabeto(dados)
    return dados

# Criar novos alfabetos
def criar_alfabeto(nome):
    # Validação do nome
    if not isinstance (nome, str):
        raise TypeError('O nome deve ser uma string.')

    if not nome.strip():
        raise ValueError('O nome não pode ser vazio.')    

    nome = nome.strip()

    # Geração do identificador
    identificador = uuid.uuid4().hex

    # Definição do caminho
    caminho = DIRETORIO_DADOS / f'{identificador}.json'

    # Geração do alfabeto
    alfabeto_padrao, alfabeto_codificado, tamanho_codigo = gerar_alfabeto()

    # Construção do dicionário
    dados = {
        'id': identificador,
        'nome': nome,
        'alfabeto_padrao': alfabeto_padrao,
        'alfabeto_codificado': alfabeto_codificado,
        'tamanho_codigo': tamanho_codigo
    }

    salvar_alfabeto(dados, caminho)
    return dados


def listar_alfabetos():

    alfabetos_validos = []
    alfabetos_invalidos = []

    for caminho in sorted(DIRETORIO_DADOS.glob('*.json')):

        try:
            dados = carregar_alfabeto(caminho)

            alfabetos_validos.append({
                'caminho': caminho,
                'dados'  : dados
            })

        # Adicionar o alfabeto a lista de válidos
        except (ValueError, TypeError, OSError) as erro:
            alfabetos_invalidos.append({
                'caminho': caminho,
                'erro': str(erro)
            })

    return alfabetos_validos, alfabetos_invalidos

def validar_caminho_alfabeto(caminho):
    caminho = Path(caminho).resolve()

    if caminho.parent != DIRETORIO_DADOS.resolve():
        raise ValueError('O alfabeto deve estar no diretório de dados.')

    return caminho

# Seleção de alfabetos
# Encapsulamento da lógica de seleção para reduzir as
# indentações e melhorar a legibilidade do código
def selecionar_alfabeto(validos):
    # Verificação da disponibilidade
    if not validos:
        print('Nenhum alfabeto válido disponivel.')
        return None
    
    # Validação da entrada
    try:
        escolha = int(input('\nSelecione um alfabeto: '))

    except ValueError:
        print('Erro: Entrada inválida. Por favor, digite apenas números inteiros.')
        return None

    # Validação do intervalo
    if not (1 <= escolha <= len(validos)):
        print('Escolha inválida.')
        return None

    # Recuperação do alfabeto selecionado
    indice = escolha - 1
    alfabeto_selecionado = validos[indice]
    caminho = alfabeto_selecionado['caminho']

    try:
        dados_selecionados = carregar_alfabeto(caminho)
        
    except (ValueError, TypeError, OSError) as erro:
        print(f'Erro ao carregar o alfabeto: {erro}')
        return None

    else:
        print(dados_selecionados['nome'])
        print('Alfabeto selecionado com sucesso.')
        return {
            'caminho': caminho,
            'dados': dados_selecionados
        }

def renomear_alfabeto(caminho, novo_nome):

    if not isinstance(novo_nome, str):
        raise TypeError('O novo nome deve ser uma String.')
    
    if not novo_nome.strip():
        raise ValueError('O novo nome não pode ser vazio.')

    novo_nome = novo_nome.strip()
    caminho = validar_caminho_alfabeto(caminho)

    dados = carregar_alfabeto(caminho)

    # Atualização do nome no dicionário
    dados['nome'] = novo_nome

    validar_dados(dados)
    atualizar_json(dados, caminho)

    return dados

def excluir_alfabeto(caminho):

    caminho = validar_caminho_alfabeto(caminho)

    if not caminho.exists():
        raise FileNotFoundError('O alfabeto não existe.')
    
    if not caminho.is_file():
        raise ValueError('O caminho não corresponde a um arquivo.')
    
    if caminho.suffix != '.json':
        raise ValueError('O arquivo deve possuir a extensão .json.')
    # Exclusão do arquivo
    caminho.unlink()

def duplicar_alfabeto(caminho, novo_nome):

    # Validação do tipo do novo nome
    if not isinstance(novo_nome, str):
        raise TypeError('O novo nome precisa ser uma string.')

    # Normalização do nome
    novo_nome = novo_nome.strip()

    # Validação do conteúdo do novo nome
    if not novo_nome:
        raise ValueError('O novo nome não pode ser vazio.')

    # Validação do caminho original
    caminho = validar_caminho_alfabeto(caminho)

    # Carregamento dos dados originais
    dados = carregar_alfabeto(caminho)

    # Geração de um novo UUID
    novo_uid = uuid.uuid4().hex

    # Definição do novo caminho
    novo_caminho = DIRETORIO_DADOS / f'{novo_uid}.json'

    # Atualização da identidade da cópia
    dados['id']   = novo_uid
    dados['nome'] = novo_nome

    # Persistência da cópia
    salvar_alfabeto(dados, novo_caminho)

    return dados

# ---------------------------------------------------------------------------
# EXPORTACAO

def exportar_alfabeto(caminho, destino):

    # Validação do caminho original
    caminho = validar_caminho_alfabeto(caminho)
    dados = carregar_alfabeto(caminho)
    destino = Path(destino).expanduser().resolve()

    if destino.suffix != '.json':
        raise ValueError('O arquivo deve possuir a extensão .json.')

    if destino.exists():
        raise FileExistsError('O arquivo de destino já existe.')

    salvar_alfabeto(dados, destino)

    return destino

def importar_alfabeto(origem):

    origem = Path(origem).expanduser().resolve()

    if not origem.exists():
        raise FileNotFoundError('O arquivo de origem não existe.')

    if not origem.is_file():
        raise ValueError('O caminho não corresponde a um arquivo.')

    if origem.suffix != '.json':
        raise ValueError('O arquivo deve possuir a extensão .json.')

    dados = carregar_alfabeto(origem)

    novo_uid = uuid.uuid4().hex
    dados['id'] = novo_uid

    caminho = DIRETORIO_DADOS / f'{novo_uid}.json'

    salvar_alfabeto(dados, caminho)

    return dados
    


if __name__ == '__main__':
    validos, invalidos = listar_alfabetos()


    print('\nALFABETOS VÁLIDOS')

    for indice, alfabeto in enumerate(validos, start=1):
        nome = alfabeto['dados']['nome']
        arquivo = alfabeto['caminho'].name

        print(f'[{indice}] {nome} | {arquivo}')

    print('\nALFABETOS INVÁLIDOS')

    for alfabeto in invalidos:
        print(alfabeto['caminho'].name)
        print(alfabeto['erro'])

    dados_selecionados = selecionar_alfabeto(validos)
    
