##########################################################
#			Ejemplo de asignaciones en Python
#						ATI - II-2014
#				Pedro Boll - Jose Espinoza
##########################################################

# Asignacion de un booleano a una variable
variable = True

# Asignacion de un entero a una variable
variable = 1000

# Asignacion de una variable a un flotante 
variable = 3.14159265359

# Asignacion de una variable un string
variable = 'este es un string de prueba'

# Asignacion de una variable a una lista
variable =  ['mi string', 1235, ['what'], 2.7]	
# Las listas son objetos iterables ademas de heterogeneas

# Asignacion de una variable a una tupla 
variable = ('mi segundo string', 12435, 1.103321231) 
# Las tuplas tambien son objetos iterables y heterogeneas pero no son mutables

# Asignacion de una variable a un dicionario
variable  = {'servidor':'localhost' , 'puerto':'8080'}

################### I/O estandar ######################

# Si deseamos capturar un string usamos raw_input()
variable = raw_input('Escribo un string:\n')
# Si deseamos imprimir por pantalla 
print variable

# Si deseamos capturar un entero o un flotante usamos input()

variable = input('Escriba un numero:\n')
# Para imprimir con formato
print variable

