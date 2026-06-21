from flask import Flask, render_template, request, redirect
from database import db
from models.tarea import Tarea

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tareas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def inicio():
    tareas = Tarea.query.all()
    return render_template("index.html", tareas=tareas)

@app.route('/crear', methods=['GET', 'POST'])
def crear():

    if request.method == 'POST':

        titulo = request.form['titulo']
        descripcion = request.form['descripcion']
        estado = request.form['estado']

        nueva = Tarea(
            titulo=titulo,
            descripcion=descripcion,
            estado=estado
        )

        db.session.add(nueva)
        db.session.commit()

        return redirect('/')

    return render_template('crear.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)