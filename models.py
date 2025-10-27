from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class Juego(db.Model):
    __tablename__ = 'juegos'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(255), nullable=False)
    precio = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f'<Juego {self.nombre}>'

class User(db.Model, UserMixin):
    __tablename__ = 'usuarios'  # Nombre real de tu tabla
    id = db.Column('id_usuario', db.Integer, primary_key=True)
    username = db.Column('usuario', db.String(50), unique=True, nullable=False)
    email = db.Column('email', db.String(100), unique=True, nullable=True)  # Si no existe en la tabla, puedes crearla
    password_hash = db.Column('clave', db.String(255), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
