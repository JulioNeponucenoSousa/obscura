import json
from pathlib import Path
from obscura.armazenamento import DIRETORIO_DADOS, carregar_alfabeto, validar_caminho_alfabeto
from obscura.arquivos import atualizar_json

DIRETORIO_CONFIG = Path(__file__).resolve().parent / 'config'
CAMINHO_CONFIG = DIRETORIO_CONFIG / 'config.json'

''' Estrutura do JSON será:
{
    "alfabeto_ativo": null
}

Quando um alfabeto for selecionado:
{
    "alfabeto_ativo": "0c24cad758b34ea7ac40b054f8fe649c.json"
}
'''

# Valida a estrutura da configuração, mas não verifica se o alfabeto realmente existe. 
# Essa responsabilidade será da função obter_alfabeto_ativo()
def validar_configuracao(dados):
    # Verificar se os dados são um dicionário
    if not isinstance(dados, dict):
        raise TypeError('Os dados devem ser um dicionário.')
    
    # Verificar se a chave 'alfabeto_ativo' existe
    if 'alfabeto_ativo' not in dados:
        raise ValueError('Chave obrigatória ausente: alfabeto_ativo.')
    
    # Recuperação do valor de alfabeto_ativo
    alfabeto_ativo = dados['alfabeto_ativo']

    # Verificação de ausência de alfabeto ativo (None)
    if alfabeto_ativo is None:
        return
    
    # Validação do tipo do valor
    if not isinstance(alfabeto_ativo, str):
        raise TypeError('O alfabeto ativo deve ser uma string ou None.')
    
    # Validação do conteúdo do valor / Rejeita quanto strings vazias exclusivamente por espaços
    if not alfabeto_ativo.strip():
        raise ValueError('O nome do arquivo não pode ser vazio.')
    
    # Validação do nome do arquivo
    if alfabeto_ativo != Path(alfabeto_ativo).name:
        raise ValueError('O alfabeto ativo deve conter apenas o nome do arquivo.')
    
    # Validação da extensão
    if Path(alfabeto_ativo).suffix != '.json':
        raise ValueError('O arquivo deve possuir a extensão .json.')


# validação, garante a existência do diretório e salva
def salvar_configuracao(dados):

    validar_configuracao(dados)
    # Garantir a existência do diretório de configuração
    CAMINHO_CONFIG.parent.mkdir(parents=True, exist_ok=True)

    if CAMINHO_CONFIG.exists():
        atualizar_json(dados, CAMINHO_CONFIG)
    else:
        with open(CAMINHO_CONFIG, 'x', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)

    # Persistência dos dados em JSON
    '''with open(CAMINHO_CONFIG, 'w', encoding='utf-8') as arquivo:
        # dados = json.dump(dados, arquivo)
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)'''
    

def carregar_configuracao():

    # Verificação da existencia do caminho
    if not CAMINHO_CONFIG.exists():
        raise FileNotFoundError('Nenhum arquivo de configuração encontrado.')
    
    # Abrir o arquivo para leitura
    with open(CAMINHO_CONFIG, 'r', encoding='utf-8') as arquivo:
        dados = json.load(arquivo)

    validar_configuracao(dados)

    return dados

# Registra alfabeto selecionado pelo usuário
def definir_alfabeto_ativo(caminho):

    # Converter o argumento para um objeto Path
    caminho = validar_caminho_alfabeto(caminho)
    
    '''# Validação da localização do arquivo
    if caminho.parent != DIRETORIO_DADOS.resolve():
        raise ValueError('O alfabeto deve estar no diretório de dados.')'''
    
    # Carregamento e validação do alfabeto
    carregar_alfabeto(caminho)

    # Construção do dicionário de configuração
    dados = {
        'alfabeto_ativo' : caminho.name
    }

    # Um erro que percebi e pesquise: to me repetindo, princípio DRY - Don't Repeat Yourself — não se repita, ja tenho a funcao salvar_configuracao
    # Persistência da configuração
    '''with open(CAMINHO_CONFIG, 'w', encoding='utf-8') as arquivo:
        # dados = json.dump(dados, arquivo)
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)
        '''
    salvar_configuracao(dados)

def obter_alfabeto_ativo():

    configuracao = carregar_configuracao()

    # Recuperação do nome do arquivo ativo
    alfabeto_ativo = configuracao['alfabeto_ativo']

    # Verificação da ausência de alfabeto ativo
    if alfabeto_ativo is None:
        return None
    
    # Reconstrução do caminho completo
    caminho = DIRETORIO_DADOS / alfabeto_ativo
    caminho = validar_caminho_alfabeto(caminho)

    '''# Validação da localização
    if caminho.parent != DIRETORIO_DADOS.resolve():
        raise ValueError('O alfabeto deve estar no diretório de dados.')'''
    
    # Carregamento e validação do alfabeto
    dados = carregar_alfabeto(caminho)

    return {
        'caminho': caminho,
        'dados': dados
    }

def desativar_alfabeto():
    dados = {
        'alfabeto_ativo': None

    }
    salvar_configuracao(dados   )

'''
if __name__ == '__main__':
    alfabeto = obter_alfabeto_ativo()

    if alfabeto is None:
        print('Nenhum alfabeto ativo.')
    else:
        print(f"Alfabeto ativo: {alfabeto['dados']['nome']}")
        print(f"Arquivo: {alfabeto['caminho'].name}")
'''