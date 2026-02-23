##########################################################
#				Ejemplo de bucles en Python
#						ATI - II-2014
#				Pedro Boll - Jose Espinoza
##########################################################

# usamos una lista por comprension con los numeros del 1 al 30
lista = range(1,31)

# Ciclo for con la lista
for i in lista: 
	print i
print "###############"

# Tambien podemos usar explicitamente la lista dentro del for
for i in range(1,11):
	print i
print "###############"

# Ciclo con un while
i=0
while i < len(lista):
	print lista[i]
	i = i+1