lista_numeros = [7, 8, 5, 13, 2]
total = sum(lista_numeros) #soma os elementos
qtd_total = len(lista_numeros) #soma os valores numericos
print(total, qtd_total)



lista_produtos = ['Notebook', 'Mouse', 'Teclado', 'Monitor']
# Exemplo 01
for i in range(4):
    print(lista_produtos[i])

# Exemplo 02
for p in lista_produtos:
    print(p)

#Exemplo 03
for i, p in enumerate(lista_produtos):
    print(i, p)