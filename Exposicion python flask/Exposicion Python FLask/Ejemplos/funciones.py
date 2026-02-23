##########################################################
#			  Ejemplo de funciones en Python
#						ATI - II-2014
#				Pedro Boll - Jose Espinoza
##########################################################

# Creamos una funcion factorial
def factorial(n): # Veamos que usamos la sentencia def
	if n==0 or n==1:
		return 1
	else:
		return n*factorial(n-1)


# Llamamos a la funcion
n = input("ingresa un numero:\n")
fact = factorial(n)
print fact