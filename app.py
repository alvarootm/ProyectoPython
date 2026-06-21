from flask import Flask, render_template, request, redirect
from database import db
from models.tarea import Tarea

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tareas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# ---------------- READ + FILTROS + BUSQUEDA + CONTADOR ----------------
@app.route('/')
def inicio():

    estado_filtro = request.args.get('estado')
    busqueda = request.args.get('busqueda')

    query = Tarea.query

    # FILTRO POR ESTADO
    if estado_filtro and estado_filtro != "Todos":
        query = query.filter_by(estado=estado_filtro)

    # BUSQUEDA POR TITULO
    if busqueda:
        query = query.filter(Tarea.titulo.contains(busqueda))

    tareas = query.all()

    # CONTADORES
    total = Tarea.query.count()
    pendientes = Tarea.query.filter_by(estado="Pendiente").count()
    completadas = Tarea.query.filter_by(estado="Completada").count()

    return render_template(
        "index.html",
        tareas=tareas,
        estado_actual=estado_filtro,
        busqueda_actual=busqueda,
        total=total,
        pendientes=pendientes,
        completadas=completadas
    )


# ---------------- CREATE ----------------
@app.route('/crear', methods=['GET', 'POST'])
def crear():

    if request.method == 'POST':

        nueva_tarea = Tarea(
            titulo=request.form['titulo'],
            descripcion=request.form['descripcion'],
            estado=request.form['estado']
        )

        db.session.add(nueva_tarea)
        db.session.commit()

        return redirect('/')

    return render_template('crear.html')


# ---------------- UPDATE ----------------
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):

    tarea = Tarea.query.get_or_404(id)

    if request.method == 'POST':

        tarea.titulo = request.form['titulo']
        tarea.descripcion = request.form['descripcion']
        tarea.estado = request.form['estado']

        db.session.commit()

        return redirect('/')

    return render_template('editar.html', tarea=tarea)


# ---------------- DELETE ----------------
@app.route('/eliminar/<int:id>')
def eliminar(id):

    tarea = Tarea.query.get_or_404(id)

    db.session.delete(tarea)
    db.session.commit()

    return redirect('/')


# ---------------- RUN ----------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)