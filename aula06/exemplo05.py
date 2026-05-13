media_vendas = []
total_vendas = []
for i in range(3):
    print(f'\nvendedor {i+1}')

    qtd = int(input('Informe quantas vendas: '))
    vendas = []

    for n in range(qtd):
        valor = float(input(f'Informe a venda {n+1}: '))
        vendas.append(valor)

    # print(vendas)       
    total = sum(vendas)
    media = total / qtd # total / len(vendas)

    total_vendas.append(total)
    media_vendas.append(media)


META = 1000 #CONSTANTE(NÃO MUDA)
META_MINIMA = 700 #CONSTANTE (NÃO MUDA)

print('\nRESULTADOS')
for i, media in enumerate(media_vendas):
    print(f'\nVendedor {i+1}')
    print(f'Total vendido: R${total_vendas[i]} ')
    print(f'Média das vendas: R${media:.2f}')

    if media >= META:
        print(f'Meta de R$ {META} atingida')
    elif media >= META_MINIMA:
        print(f'Bateu a meta mínima de R$ {META_MINIMA}')
    else:
        print('Abaixo da Meta')

