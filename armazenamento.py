import json
from pathlib import Path
from gerador import gerar_alfabeto
from validar import validar_alfabeto

# Transformei de uma lista para dupla, o conteudo nao precisa ser alterado
CHAVES_OBRIGATORIAS = (
    'nome',
    'alfabeto_padrao',
    'alfabeto_codificado',
    'tamanho_codigo'
)

CAMINHO = Path(__file__).resolve().parent / 'dados' / 'alfabeto.json'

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


def salvar_alfabeto(dados):

    # Validação dos dados recebidos
    validar_dados(dados)

    # Garantir a existência do diretório
    CAMINHO.parent.mkdir(parents=True, exist_ok=True)

    # Persistência dos dados em JSON
    with open(CAMINHO, 'x', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)


def carregar_alfabeto():

    # Leitura dos dados
    with open(CAMINHO, 'r', encoding='utf-8') as arquivo:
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

    
if __name__ == '__main__':
    dados = obter_alfabeto()

    print(dados['nome'])
    print(dados['alfabeto_padrao'])
    print(dados['alfabeto_codificado'])
    print(dados['tamanho_codigo'])


'''with open('teste.json', 'w', encoding='utf-8') as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=4)

with open('teste.json', 'r', encoding='utf-8') as arquivo:
    dados_carregados = json.load(arquivo)

print(dados_carregados)
print(dados_carregados['alfabeto_padrao'])
print(dados_carregados['alfabeto_codificado'])'''
