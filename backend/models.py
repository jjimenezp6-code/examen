from database import db

class Reto(db.Model):
    __tablename__ = "retos"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.String(500), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    dificultad = db.Column(db.String(20), nullable=False)  # bajo, medio, alto
    estado = db.Column(db.String(20), nullable=False, default="pendiente")  # pendiente, en proceso, completado

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descripcion": self.descripcion,
            "categoria": self.categoria,
            "dificultad": self.dificultad,
            "estado": self.estado
        }
