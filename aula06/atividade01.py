#Um professor precisa organizar rapidamente o resultado final de seus alunos após duas avaliações. Para isso é preciso desenvolver um programa,
#que registre as notas de 4 provas para 15 estudantes e calcule a média de cada um.  Ao final, o sistema deve apresentar o resultado individual 
#de cada estudante, informando a média obtida e se ele foi aprovado ou reprovado, considerando média mínima de 7,0 para aprovação. 
# 1 - Armazenar as médias dos estudantes em uma lista. 2 - Calcular a média de cada estudante.  3 -Verificar se a média é maior igual a 7 (aprovado ou reprovado). 
# 4 -Exibir os resultados para cada estudante. 
total_notas = []
total_media = []

for a in range(6):
    print(f'\nAluno {a+1}')
    total = []

    for n in range(4):
        nota = float(input(f'informe a nota {n+1}:'))
        total.append(nota)

    soma = sum(total)
    media = soma / 4

    total_notas.append(soma)
    total_media.append(media)

print('\nRESULTADOS')
for a, media in enumerate(total_media):
    print(f'\nAluno {a+1}')
    print(f'Total das notas: {total_notas}')
    print(f'Média das notas: {media:.2f}')

    if media >= 7:
        print(f'Média atingida')
    else:
        print(f'Reprovado abaixo da média')






