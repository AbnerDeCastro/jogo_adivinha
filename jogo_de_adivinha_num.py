import random
random.randint(0,10)

numero_minimo = int(input('Digite o numero minimo do intervalo?\n'))
numero_maximo = int(input('Qual o numero maximo do intervalo?\n'))

tentativas = int(input('Quantas tentativas para acertar?\n'))
numero_sorteado = random.randint(numero_minimo, numero_maximo)

while True:
    tentativas = int(input(f'Digite um numero entre {numero_minimo} e {numero_maximo}.\n'))
    if tentativas == numero_sorteado:
        print('Parabens você acertou o numero')
        break
    else:
        tentativas -= 1 #tentativas = tentativas -1
    if tentativas == 0:
        print(f'Você não acertou o numero é não tem mais tentativas, o numero era {numero_sorteado}')
        break
    else:
        print(f'Numero errado. Tente novamente Você ainda tem {tentativas} tentativas.')