frase = input ("ingrese una frase: ")

print("Lista: ", frase.split() )

print("Frase en mayusculas: ")
cadena1 = frase.upper()
for mayusculas in cadena1.split():
    print(mayusculas)

cadena = input(print("¿Que palabra quieres contar en la frase? "))
print("Aparece:",frase.count(cadena ,1),"veces")

remplazo = input(print("Ingrese la palabra que desea remplazar "))
remplazo2= input(print("¿Por cual la quieres remplazar? "))
Final = frase.replace(remplazo, remplazo2) 

print("frase modificada: ", Final)







