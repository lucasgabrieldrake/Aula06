lista_produtos = ['Notebook', 'Mouse', 'Teclado', 'Monitor']

lista_produtos[0] = 'PC' #Adiciona e substitui na posição que o programador quer
lista_produtos.append('WebCam') #Adiciona no final
lista_produtos.insert(2,'Headset') #Adiciona na posição especifica que o programador informa
lista_produtos.pop() #Apaga o último
lista_produtos.remove('Monitor') #Remove o elemento
lista_produtos.clear()

del lista_produtos[0] #Apaga pelo indice (se não especificar apaga tudo)
print(lista_produtos)