from flask import Flask, redirect, url_for
from models import db
from controlador_juego import init_routes
from auth import auth
from flask_login import LoginManager, current_user

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://joshua:windy17@localhost/prograweb'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = '123456789'

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.init_app(app)

from models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

init_routes(app)

app.register_blueprint(auth, url_prefix='/auth')

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('listar_juegos')) 
    return redirect(url_for('auth.login'))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(port=8000, debug=True)
