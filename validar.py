def validar_alfabeto(alfabeto_padrao, alfabeto_codificado, tamanho_codigo):
    if len(alfabeto_padrao) != len(alfabeto_codificado):
        raise ValueError('Alfabetos com tamanhos incompatíveis.')