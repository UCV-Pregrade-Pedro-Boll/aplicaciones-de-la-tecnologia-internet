from flask import *

app = Flask(__name__, template_folder = 'vistas', static_folder = 'controladores')

@app.route('/')
def index():
	return "Bienvenido a mi app en flask"

@app.route('/saludar')
def saludo():
	nombre = request.args.get('name')
	apellido = request.args.get('lastname')
	#print apellido
	return render_template('saludar.html', nombre = nombre+" "+apellido)

@app.route('/form')
def form():
		return render_template('autenticar.html')

@app.route('/login', methods=['POST'])
def login():
	user = request.form['usuario']
	password  = request.form['pass']
	if user == 'pedro.boll' and password == '123456':
		return render_template('saludar.html',nombre = user)
	return render_template('autenticar.html')

if __name__ == '__main__':
	app.debug = True
	app.run()