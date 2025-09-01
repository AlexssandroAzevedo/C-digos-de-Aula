vendas_Jan = 1000
despesas_Jan = 500

vendas_fev = 2000
despesas_fev = 800

vendas_mar = 3000
despesas_mar = 1100

lucro_jan = ( vendas_Jan - despesas_Jan)
lucro_fev = ( vendas_fev - despesas_fev)
lucro_mar = ( vendas_mar - despesas_mar)

Lucro_Tri = (lucro_jan) + (lucro_fev) + (lucro_mar) / 3

print( '\nO lucro de Janeiro foi R$' ,lucro_jan )
print( '\nO lucro de Fevereiro foi R$' ,lucro_fev )
print( '\nO lucro de Março foi R$' ,lucro_mar )

print( '\n\nO lucro de trimestral foi R$', round(Lucro_Tri, 2) )




