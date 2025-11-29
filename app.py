from flask import Flask, render_template, request, flash, redirect, url_for, make_response
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SECRET_KEY'] = 'uma-chave-secreta-muito-segura-que-ninguem-vai-adivinhar'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite'

db = SQLAlchemy(app)

class Usuario(db.Model):
    id = db.Column(db.Integer, nullable=False, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    senha = db.Column(db.String(120), nullable=False)
    idade = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<User(id='{self.id}', email='{self.email}', senha='{self.senha}', idade='{self.idade}')>"

@app.route('/register', methods=['GET', 'POST'])
def register():
    user_id = request.cookies.get('user_id')
    if user_id: return redirect(url_for('index'))

    message = "Cadastre-se para acessar nossos serviços"
    if request.method == "POST":
        nome = request.form.get('username')
        email = request.form.get('email')
        senha = request.form.get('password')
        idade = request.form.get('age')

        if not Usuario.query.filter_by(email=email).first():
            usuario = Usuario (
                nome=nome,
                email=email,
                senha=senha,
                idade=int(idade)
            )
            db.session.add(usuario)
            db.session.commit()

            resp = make_response(redirect(url_for('index')))
            resp.set_cookie('user_id', str(usuario.id), 60*30)
            return resp
        
        message = "Já existe um usuário com o mesmo email"

    flash(message=message)
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    user_id = request.cookies.get('user_id')
    if user_id: return redirect(url_for('index'))

    message = "Faça login para acessar nossos serviços"
    if request.method == "POST":
        email = request.form.get('email')
        senha = request.form.get('password')
        if usuario:=Usuario.query.filter_by(email=email).first():
            if usuario.senha == senha:
                resp = make_response(redirect(url_for('index')))
                resp.set_cookie('user_id', str(usuario.id), 60*30)
                return resp
        message = "Usuário ou senha inválidos(s)"
    flash(message=message)
    return render_template('login.html')

@app.route('/logout')
def logout():
    resp = make_response(redirect(url_for('index')))
    resp.set_cookie('user_id', '', expires=0)
    return resp

@app.route('/account/remove')
def remover_conta():
    user_id = request.cookies.get('user_id')
    Usuario.query.filter_by(id=int(user_id)).delete()
    db.session.commit()

    resp = make_response(redirect(url_for('index')))
    resp.set_cookie('user_id', '', expires=0)
    return resp

@app.route('/')
def index():
    user_id = request.cookies.get('user_id')
    if not user_id: return redirect(url_for('login'))
    
    usuario = Usuario.query.get(int(user_id))
    return render_template('index.html', usuario=usuario)

if __name__ == "__main__":
  with app.app_context():
    db.create_all()
    app.run(debug=True)