import psycopg2

class User:
  def __init__(self,email= None):
  	if email:
  		connection = psycopg2.connect('dbname=ati_prueba  user=pedro password=220691 host=localhost')
  		query = connection.cursor()
  		query.execute('select email,password from users where email = %s ',(email,))
  		result = query.fetchone()
  		if result:
  			self.email = result[0] 
  			self.password = result[1]
  		else:
  			self.email = None
  			self.password = None
  		query.close()
  		connection.close()
    

class Users:
  def __init__(self):
	connection = psycopg2.connect('dbname=ati_prueba  user=pedro password=220691 host=localhost')
	query = connection.cursor()
	query.execute('select email,password from users')
	results = query.fetchall()
	if results:
		self.all = results
	else:
		self.all = None
	query.close()
	connection.close()    
