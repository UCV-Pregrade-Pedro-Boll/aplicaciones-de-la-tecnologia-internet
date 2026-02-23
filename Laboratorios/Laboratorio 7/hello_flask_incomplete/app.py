from flask import *
from models.user import *

app = Flask (__name__, template_folder = 'views', static_folder = 'statics')

# Routes goes here
@app.route('/')
def index():
  return 'Hello Flask'

@app.route('/sayhello')
def sayhello():
  name = request.args.get('name')
  return render_template('say.html', name = name)

@app.route('/form')
def form():
  return render_template('form.html')

@app.route('/login', methods = ['POST'])
def pedro():
  email = request.form['Email']
  password = request.form['Password']
  user= User(email = email)
  if user and user.password == password:
    return render_template('say.html')
  return render_template('form.html')

@app.route('/users')
def hola():
  return render_template('users.html',users= Users())

if __name__ == '__main__':
  app.debug = True
  app.run( host = '0.0.0.0', port = 5000 )


