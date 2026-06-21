from database import db

class Tarea(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200))
    estado = db.Column(db.String(20))