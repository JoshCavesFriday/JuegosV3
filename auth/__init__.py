from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User
from .forms import LoginForm, RegisterForm

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    # Si no hay usuarios registrados, redirigir al registro
    if User.query.count() == 0:
        flash("No hay usuarios registrados. Por favor crea uno nuevo.", "info")
        return redirect(url_for('auth.register'))

    if current_user.is_authenticated:
        return redirect(url_for('juegos'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)

            next_page = request.args.get('next')
            if not next_page or not next_page.startswith('/'):
                next_page = url_for('juegos')
            return redirect(next_page)

        flash('Usuario o contraseña incorrectos', 'danger')

    return render_template('login.html', form=form)


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión', 'success')
    return redirect(url_for('auth.login'))

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('juegos'))

    form = RegisterForm()
    if form.validate_on_submit():
        # Verificar si el email ya está registrado
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash("El correo ya está registrado", "warning")
            return redirect(url_for("auth.register"))

        # Crear nuevo usuario
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()

        flash('Usuario registrado correctamente', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html', form=form)

