''' a = str (input( "\nDigite o nome do Vendedor:\n"))
b = str (input(" Escreva o seu email: ")) 

c = float(input("Escreva o faturamento bruto da empresa: "))
d = float(input("digite o valor do imposto a ser cobrado: "))
e = float( c * d )
print(" o Lucro da empresa foi: ", round( e, 2)) '''


#Listas

vendas = [100, 50, 15, 20, 30, 300]
print(vendas)


#soma elementos da lista

total_vendas = float(sum(vendas))
print(total_vendas)


#tamanho da lista 

quantidade_vendas = len(vendas)
print(quantidade_vendas)


# maximo e mínimo

print(max(vendas))
print(min(vendas))

# verificar elemento da lista


lista_produtos = [ " iphone, airpod, ipad, macbook "]
print("apple" in lista_produtos)

produto_procurado = input(" pesquise o nome do produtos: ")
print(produto_procurado in lista_produtos) 

lista_produtos=["iphone, airpod, ipad, airpod, macbook"]
print(lista_produtos.count("airpod"))



lista_produtos.sort() #ordem alfabetica
lista_produtos.reverse #ordem alfabetica inversa
print(lista_produtos)
      
precos_produtos.sort()
precos_produtos.reverse
print(precos_produtos)