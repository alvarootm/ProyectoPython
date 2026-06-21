from database import db
from datetime import datetime

class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(200))
    estado = db.Column(db.String(20))

    # NUEVOS CAMPOS
    fecha_creacion = db.Column(db.Date, default=datetime.utcnow)
    hora_creacion = db.Column(db.Time, default=lambda: datetime.utcnow().time())