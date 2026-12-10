
'''mensagem_usuario = 'p56x12r23z90'

for i in range(0, len(mensagem_usuario), 3):
    codigo = mensagem_usuario[i:i + 3]
    print(codigo)'''


#  1 --- Linha 26 - configuracao.py
# validacao se o alfabeto está ativo
dados = {
    'alfabeto_ativo': 'alfabeto.json',
    # 'nome': 'nome.json'
}

print('alfabeto_ativo' in dados)
print('nome' in dados)  

if 'nome' not in dados:
    print('Chave inexistente')


print(Path('alfabeto.json').suffix)
print(Path('documento.txt').suffix)
print(Path('arquivo').suffix)
