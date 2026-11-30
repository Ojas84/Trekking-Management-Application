from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from services.staff_service import *
from utils.decorators import staff_required

staff_bp = Blueprint("staff", __name__)

# Dashboard
@staff_bp.route("/dashboard", methods=["GET"])
@jwt_required()
@staff_required()
def get_dashboard():
    response, status_code = dashboard_data()
    return jsonify(response), status_code

# My Treks
@staff_bp.route("/treks", methods=["GET"])
@jwt_required()
@staff_required()
def get_my_treks():

    response, status_code = get_treks()

    return jsonify(response), status_code

@staff_bp.route("/treks/<int:trek_id>", methods=["PUT"])
@jwt_required()
@staff_required()
def update_my_trek(trek_id):
    data = request.get_json()

    response, status_code = update_trek( trek_id, data)

    return jsonify(response), status_code

# Participants

@staff_bp.route("/participants/<int:trek_id>", methods=["GET"])
@jwt_required()
@staff_required()
def get_participants_route(trek_id):

    response, status_code = get_participants(trek_id)
    return jsonify(response), status_code