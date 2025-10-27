from flask import render_template, request, redirect, url_for
from models import db, Juego
from flask_login import login_required

def init_routes(app):
    @app.route('/')
    @login_required
    def juegos():
        juegos = Juego.query.all()
        return render_template('juegos.html', juegos=juegos)
    
    @app.route('/guardar_juego', methods=['GET', 'POST'])
    @login_required
    def guardar_juego():
        if request.method == 'POST':
            nombre = request.form['nombre']
            descripcion = request.form['descripcion']
            precio = float(request.form['precio'])
            
            nuevo_juego = Juego(nombre=nombre, descripcion=descripcion, precio=precio)
            db.session.add(nuevo_juego)
            db.session.commit()
            
            return redirect('/')
        return render_template('agregar_juego.html')
    
    @app.route('/eliminar/<int:id>')
    @login_required
    def eliminar_juego(id):
        juego = Juego.query.get_or_404(id)
        db.session.delete(juego)
        db.session.commit()
        return redirect('/')
    
    @app.route('/editar/<int:id>', methods=['GET', 'POST'])
    @login_required
    def editar(id):
        juego = Juego.query.get_or_404(id)
        if request.method == 'POST':
            juego.nombre = request.form['nombre']
            juego.descripcion = request.form['descripcion']
            juego.precio = float(request.form['precio'])
            db.session.commit()
            return redirect('/')
        return render_template('editar_juego.html', juego=juego)

