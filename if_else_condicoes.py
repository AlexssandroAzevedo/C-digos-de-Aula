vendas = 1500
meta = 1600

# > maior que
# < menor que
# >= maior ou igual
#<=menor ou igual
# == igual
# != diferente


if vendas > meta:
    print(" Vendedor ganha bonus ! ")
    print("bateu a meta de vendas !")
    bonus = 0.1 * vendas
    print("Bonus do vendedor:", bonus)

    #tudo que acontece se a condição for verdadeira
    #outra condição

else:
    print("vendedor não ganha bonus")
    print("Não bateu a meta de vendas")

#tudo que aconetece se as condiçoes não forem verdadeiras
#outras condiçoes



# cenário 3 
vendas = 2600
meta1 = 1300  #ganhar 10%
meta2 = 2000  #ganhar 13%
meta3 = 2500  #ganhar 15%


if vendas >= 2500:
    bonus = 0.15 * vendas

elif vendas >= 2000:
    bonus = 0.13 * vendas

elif vendas >= 1300:
    bonus = 0.1 * vendas

else:
    bonus = 0 

    print("Bonus:", bonus)





