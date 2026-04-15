from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Donacion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50))
    cantidad = db.Column(db.String(50))
    estado = db.Column(db.String(50), default="pendiente")

class Beneficiario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))