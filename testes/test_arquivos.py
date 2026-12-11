import json 
import pytest
from arquivos import atualizar_json

def test_atualizar_json_com_sucesso(tmp_path):

    # ARRANGE — Preparação

    caminho = tmp_path / 'alfabeto.json'

    dados_originais = {
        'nome': 'Alfabeto original'
    }

    # Criar o arquivo JSON original

    # Definir os novos dados

    # ACT — Execução

    # Executar atualizar_json()

    # ASSERT — Verificação

    # Ler o arquivo atualizado

    # Comparar o resultado com os novos dados