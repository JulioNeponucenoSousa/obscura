import json
import estudo_pytest
from arquivos import atualizar_json


def test_atualizar_json_com_sucesso(tmp_path):

    # ARRANGE — Preparação
    caminho = tmp_path / 'alfabeto.json'

    dados_originais = {
        'nome': 'Alfabeto original'
    }

    with open(caminho, 'w', encoding='utf-8') as arquivo:
        json.dump(dados_originais, arquivo, ensure_ascii=False, indent=4)

    novos_dados = {
        'nome': 'Alfabeto atualizado'
    }

    # ACT — Execução
    atualizar_json(novos_dados, caminho)

    # ASSERT — Verificação
    with open(caminho, 'r', encoding='utf-8') as arquivo:
        dados_atualizados = json.load(arquivo)

    assert dados_atualizados == novos_dados

    # Verificação de arquivos temporários residuais
    assert list(tmp_path.glob('*.tmp')) == []

