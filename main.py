alfabeto_padrao     = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
alfabeto_codificado = ['x12', 'k34', 'p56', 'm78', 'z90', 'r23', 't45', 'n67', 'j89']   

mensagem_usuario = input('Dígite o que deseja codificar: ')
mensagem_codificada = ''

'''A relação entre as duas listas ocorre pelo índice, portanto: 
print(alfabeto_padrao[2])      # c
print(alfabeto_codificado[2])  # p56'''


for letra in mensagem_usuario:
    indice = alfabeto_padrao.index(letra)
    # print(indice, end='')
    codigo = alfabeto_codificado[indice]
    mensagem_codificada += codigo
print(mensagem_codificada)