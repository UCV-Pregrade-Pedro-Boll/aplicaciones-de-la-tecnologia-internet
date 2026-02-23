##########################################################
#	Ejemplo de paradigma orientado a objetos en Python
#						ATI - II-2014
#				Pedro Boll - Jose Espinoza
##########################################################

# Definimos una clase
class Persona:
	def __init__(self,nombre,edad):
		self.nombre = nombre
		self.edad = edad
	def mostrar_nombre(self):
		print self.nombre
	def mostrar_edad(self):
		print self.edad(num)


# Creamos un objeto de la clase Persona
humano = Persona("Pedro",23)

# Mostramos como podemos acceder a los atributos y/o metodos
print humano.mostrar_nombre()
print humano.edad