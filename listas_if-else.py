lista_produto =  [ " airpod" , "ipad", "iphone" , "macbook" ]
produto_procurado = input("procure um produto: ")
produto_procurado = produto_procurado.lower()

if produto_procurado in lista_produto:
    print(" produto em estoque")

else:
    print(" não temos esse produto em estoque")
