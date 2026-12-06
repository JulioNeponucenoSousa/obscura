import json
from pathlib import Path
from gerador import alfabeto_padrao, alfabeto_codificado, tamanho_codigo


dados = {
    'nome': 'Alfabeto padrão',
    'alfabeto_padrao': alfabeto_padrao,
    'alfabeto_codificado': alfabeto_codificado,
    'tamanho_codigo': tamanho_codigo
}

caminho = Path('alfabeto.json')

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

    with open(caminho, 'w', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)

    dados_carregados = dados

print(dados_carregados['alfabeto_padrao'])


'''with open('teste.json', 'w', encoding='utf-8') as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=4)

with open('teste.json', 'r', encoding='utf-8') as arquivo:
    dados_carregados = json.load(arquivo)

print(dados_carregados)
print(dados_carregados['alfabeto_padrao'])
print(dados_carregados['alfabeto_codificado'])'''
