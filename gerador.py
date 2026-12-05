import string
import random

'''print(string.ascii_lowercase)
print(string.ascii_uppercase)
print(string.digits)
print(string.punctuation)

alfabeto = list(string.ascii_lowercase)

print(alfabeto)
print(len(alfabeto))

letra = random.choice(string.ascii_lowercase)
numero = random.randint(10, 90)
print(f'{letra}{numero}')'''

alfabeto_padrao = list(string.ascii_lowercase)
alfabeto_codificado = []

while len(alfabeto_codificado) < len(alfabeto_padrao):
    letra  = random.choice(string.ascii_lowercase)
    numero = random.choice(string.digits) + random.choice(string.digits)

    codigo = f'{letra}{numero}'

    if codigo not in alfabeto_codificado:
        print('codigo aceito e nao repetido')
        alfabeto_codificado.append(codigo)

    else:
        print('codigo repetido, descartadao')

print(alfabeto_padrao)
print(alfabeto_codificado)