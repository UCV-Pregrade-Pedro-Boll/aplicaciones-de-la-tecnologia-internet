##########################################################
#			Ejemplo de condicionales en Python
#						ATI - II-2014
#				Pedro Boll - Jose Espinoza
##########################################################

# Declaramos una serie de variables booleanas 
var1 = True
var2 = False

# Observamos la sentencia if 
if var1 :
	print "Se imprime esto"

# Observemos las estructura de if - else
if var1 and var2:
	# Note que el conector logico es and para el y or para el o
	print "Si es verdad imprime esto"
else:
	print "fue falso y se imprime esto otro"

# Ahora veamos la estructura de un if-elif-else
if var2:
	print "Primera condicion"
elif var1: 
	print "Segunda condicion"
else:
	print "Por aqui no pasara"

# Por ultimo la negacion o not

if ~var2:
	print "imprimo"

#################### Comparaciones #########################

var1 = 1
var2 = 2

if var1 > var2:
	print "primera condicion"  
elif var1 >= var2:
	print "segunda condicion"
elif var1 < var2:
	print "tercera condicion"
elif var1 <= var2:
	print "cuarta condicion"
else:
	print "final"