#contador = 0
#while contador < 4:
 #   print(contador)
  #  contador += 1

while True:
    numero = int(input('Informe um número: '))

    dobro = numero * 2
    triplo = numero * 3
    quadrado = numero * numero

    print(f'O dobro é {dobro}: ')
    print(f'O triplo é {triplo}: ')
    print(f'O quadrado é {quadrado}: ')

    #condição de parada
    resposta = input('\nQuer continuar? [S/N]: ').strip().upper()[0] #o colchete com 0 significa que ele só pega a 1 letra!
    if resposta == 'N':
        break
