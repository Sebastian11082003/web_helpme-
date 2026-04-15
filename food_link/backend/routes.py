from flask import Blueprint, request, jsonify
from models import db, Donacion, Beneficiario

routes = Blueprint("routes", __name__)

# ✅ Crear donación
@routes.route("/donaciones", methods=["POST"])
def crear_donacion():
    data = request.json

    nueva = Donacion(
        tipo=data["tipo"],
        cantidad=data["cantidad"]
    )

    db.session.add(nueva)
    db.session.commit()

    return {"message": "Donación creada"}

# ✅ Listar donaciones
@routes.route("/donaciones", methods=["GET"])
def listar_donaciones():
    donaciones = Donacion.query.all()

    return jsonify([
        {
            "id": d.id,
            "tipo": d.tipo,
            "cantidad": d.cantidad,
            "estado": d.estado
        }
        for d in donaciones
    ])

# ✅ Asignar donación
@routes.route("/asignar", methods=["POST"])
def asignar():
    data = request.json

    donacion = Donacion.query.get(data["donacion_id"])
    donacion.estado = "asignado"

    db.session.commit()

    return {"message": "Asignada"}