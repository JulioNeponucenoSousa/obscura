import json
from pathlib import Path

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

def validar_configuracao(dados):
    # Verificar se os dados são um dicionário
    if not isinstance(dados, dict):
        raise TypeError('Os dados devem ser um dicionário.')
    
    # Verificar se a chave 'alfabeto_ativo' existe