medias = []
quantidade_estudante = 3
for i in range(quantidade_estudante):
    print(f'\nEstudante {i+1}')

    notas = []
    for n in range(4):
        nota = float(input('Informe a nota: '))
        notas.append(nota)

    media = sum(notas) / len(notas) # / 4
    medias.append(media)

for i, media in enumerate(medias):
  #  print(i, media)
    print(f'\n{i+1} Estudante\nMédia: {media}')

    if media >= 7:
        print(f'Estudante Aprovado.')
    else:
        print(f'Estudante Reprovado.')