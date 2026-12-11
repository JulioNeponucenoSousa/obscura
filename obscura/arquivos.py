import json
import os
import tempfile
from pathlib import Path

def atualizar_json(dados, caminho):
    # Objeto Path
    caminho = Path(caminho)

    if not caminho.exists():
        raise FileNotFoundError('O arquivo não existe.')

    if not caminho.is_file():
        raise ValueError('O caminho informado não corresponde a um arquivo.')

    caminho_temporario = None
    
    try:
        # Criação do arquivo temporário
        with tempfile.NamedTemporaryFile(
                mode='w',
                encoding='utf-8',
                dir=caminho.parent,
                suffix='.tmp',
                delete=False
            ) as arquivo:
        
                # Recuperação do caminho temporário
                caminho_temporario = Path(arquivo.name)
        
                json.dump(dados, arquivo, ensure_ascii=False, indent=4)

        # Substituição atômica
        os.replace(caminho_temporario, caminho)
        
    finally:
        # Limpeza de arquivos temporários residuais
        if caminho_temporario is not None and caminho_temporario.exists():
            caminho_temporario.unlink()