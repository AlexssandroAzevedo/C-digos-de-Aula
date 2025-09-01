try:
    numero1 = int(input("digite o primeiro numero:"))
    numero2 = int(input("digite o segundo numero:"))
    numero3 = int(input("digite o terceiro numero:"))

    print(f"Os numeros digitados foram: \n{numero1} \n{numero2} \n{numero3}" )
except ValueError:
#código que será executado se der erro
    print(" Entrada inválida ! Por favor, digite apenas numeros.")



