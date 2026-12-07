import json
from pathlib import Path
from gerador import gerar_alfabeto
from validar import validar_alfabeto

chaves_obrigatorias = [
    'nome',
    'alfabeto_padrao',
    'alfabeto_codificado',
    'tamanho_codigo'
]

caminho = Path(__file__).resolve().parent / 'dados' / 'alfabeto.json'
caminho.parent.mkdir(parents=True, exist_ok=True)

if caminho.exists():
    print('O caminho existe')

    try:
        with open(caminho, 'r', encoding='utf-8') as arquivo:
            dados_carregados = json.load(arquivo)

    except json.JSONDecodeError:
        print('O arquivo está corrompido ou foi modificado manualmente.')
        raise SystemExit(1)

else:
    print('O arquivo não existe.')

    alfabeto_padrao, alfabeto_codificado, tamanho_codigo = gerar_alfabeto()

    dados = {
    'nome': 'Alfabeto padrão',
    'alfabeto_padrao': alfabeto_padrao,
    'alfabeto_codificado': alfabeto_codificado,
    'tamanho_codigo': tamanho_codigo
    }

    with open(caminho, 'w', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)

    dados_carregados = dados

# Valida se os dados são um dicionário
if not isinstance(dados_carregados, dict):
    raise TypeError('Os dados carregados devem ser um dicionário.')

# Validação das chaves obrigatórias
for chave in chaves_obrigatorias:
    if chave not in dados_carregados:
        raise ValueError(f'Chave obrigatória ausente: {chave}')
    
nome = dados_carregados['nome']

if not isinstance(nome, str):
    raise TypeError('O nome deve ser uma string')

if not nome.strip():
    raise ValueError('O nome não pode ser vazio.')

validar_alfabeto(
    dados_carregados['alfabeto_padrao'],
    dados_carregados['alfabeto_codificado'],
    dados_carregados['tamanho_codigo']
)

# Validação do nome do alfabeto


print(dados_carregados['alfabeto_padrao'])


'''with open('teste.json', 'w', encoding='utf-8') as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=4)

with open('teste.json', 'r', encoding='utf-8') as arquivo:
    dados_carregados = json.load(arquivo)

print(dados_carregados)
print(dados_carregados['alfabeto_padrao'])
print(dados_carregados['alfabeto_codificado'])'''
