lista_precos = [1900, 1000, 800, 3000]
# imposto
# aliquota 1 - IR - 0.2
# aliquota 2 - ISS - 0.15
# aliquita 3 - CSLL - 0.05

def calcula imposto_total(preco):
    if preco <= 2000:
        imposto_ir = 0.2 * preco
    else:
        imposto_ir = 0.3 * preco

    imposto_ir = 0.2 * preco
    imposto_iss = 0.15 * preco
    imposto_csll = 0.05 * preco
    imposto_total = imposto_ir + imposto_csll + imposto_iss
    return imposto_total


for preco in lista_precos:
    imposto_total = calcula_imposto_total(preco)
print(f"O Valor total do imposto sobre o produto de R${preco} é de R${imposto_total}")
