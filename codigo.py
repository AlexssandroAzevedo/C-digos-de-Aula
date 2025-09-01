print(" MEU CÓDIGO PYTHON ")

x = str(input( "\nDigite o nome do Vendedor:\n"))
a = int(input( "Digite o valor das vendas em ABRIL:" ))
b = int(input( "Digite o valor das vendas em MAIO:" ))
c = int(input( "Digite o valor das vendas em JUNHO:" ))

e = str(input("\nDigite o email para contato:"))
d = int(input("Digite o tempo de contrato de trabalho em anos:"))


print(" \n\nO valor das vendas de ABRIL, MAIO e em JUNHO foi de:", a, b, c )
print(" O lucro do período foi: ", ((a + b + c)/3))
print(len(e)) #contagem de caracteres

print(e[5])   #solicitar caracter entre as []
print(e[-5])  #solicitar caracter do final para o inicio 
print(e[:7])  #solicitar a informação a partir de um ponto
print(e[0:7]) #solicitar informação de um ponto a partir de um outro ponto
novo_email = e.replace("gmail.com" , "yahoo.com") #substitui o que está entre as "" por o que está entre as "" após a virgula
print(novo_email)
0

