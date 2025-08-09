from flask import Blueprint, request, jsonify
from database import db
from models import Reto

routes = Blueprint("routes", __name__)

@routes.route("/retos", methods=["POST"])
def crear_reto():
    data = request.get_json() or {}
    required = ["titulo", "descripcion", "categoria", "dificultad"]
    if not all(k in data for k in required):
        return jsonify({"error": "Faltan campos obligatorios"}), 400
    reto = Reto(
        titulo=data["titulo"],
        descripcion=data["descripcion"],
        categoria=data["categoria"],
        dificultad=data["dificultad"],
        estado=data.get("estado", "pendiente")
    )
    db.session.add(reto)
    db.session.commit()
    return jsonify({"message": "Reto creado", "reto": reto.to_dict()}), 201

@routes.route("/retos", methods=["GET"])
def listar_retos():
    categoria = request.args.get("categoria")
    dificultad = request.args.get("dificultad")

    query = Reto.query
    if categoria:
        query = query.filter_by(categoria=categoria)
    if dificultad:
        query = query.filter_by(dificultad=dificultad)

    retos = [r.to_dict() for r in query.all()]
    return jsonify(retos), 200

@routes.route("/retos/<int:reto_id>", methods=["PATCH"])
def actualizar_estado(reto_id):
    reto = Reto.query.get_or_404(reto_id)
    data = request.get_json() or {}
    if "estado" in data:
        reto.estado = data["estado"]
        db.session.commit()
    return jsonify(reto.to_dict()), 200

@routes.route("/retos/<int:reto_id>", methods=["DELETE"])
def eliminar_reto(reto_id):
    reto = Reto.query.get_or_404(reto_id)
    db.session.delete(reto)
    db.session.commit()
    return jsonify({"message": "Reto eliminado"}), 200
