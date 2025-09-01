lista_produtos = ["airpod", "ipad", "iphone", "macbook"]
precos = [2000, 9000, 6000, 11000]

dic_produtos = {"airpod": 2000, "ipad": 9000, "iphone":6000, "macbook":11000 }

#pegar um elemento
'''print(dic_produtos["iphone"])

#editar um elemento
dic_produtos["iphone"] = dic_produtos["iphone"] * 1.3
print(dic_produtos)

# quantidade de itens da lista de produto
print(len(dic_produtos))


#retirar um item do dicionário
dic_produtos.pop("airpod")
print(dic_produtos)

#adicionar um item na lista
dic_produtos["DELL"] = 4000
print(dic_produtos)

#VERIFICAR SE UM ITEM EXISTE NO DICIONARIO
if "airpod" in dic_produtos:
    print("existe o produto")
else:
    print("Não existe o produto")


#verificar se existe um valor no dicionario
if 9000 in dic_produtos.values():
    print("Existe o valor ")

else:
    print("não existe o valor")'''

nome_produto = input("Nome do produto:")
preco_produto = input("Preço do produto:")

# Cadastrar o novo produto(se o produto não existir)
# caso o produto exista, ele vai editar o produto

nome_produto = nome_produto.lower()
preco_produto = float(preco_produto)

dic_produtos[nome_produto] = preco_produto
print(dic_produtos)

#além disso, o produto tem que atualizar oproço de todos os produtos para novos valores em 10% a mais do que o preço original

produto = "airpod"

novo_preco = dic_produtos[produto] * 1.1
dic_produtos[produto] = novo_preco

print(dic_produtos)

for produto in dic_produtos:
    novo_preco = dic_produtos[produto] * 1.1
    dic_produtos[produto] = round(novo_preco, 2)

    print(dic_produtos)


