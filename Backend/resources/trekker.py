from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from services.trekker_service import *
from utils.decorators import trekker_required

trekker_bp = Blueprint("trekker", __name__)

# Dashboard
@trekker_bp.route("/dashboard", methods=["GET"])
@jwt_required()
@trekker_required()
def get_dashboard():

    response, status_code = dashboard_data()
    return jsonify(response), status_code

# Browse available treks

@trekker_bp.route("/treks", methods=["GET"])

@jwt_required()
@trekker_required()

def get_all_treks():

    response, status_code = get_treks()
    return jsonify(response), status_code

# Book a trek

@trekker_bp.route("/bookings", methods=["POST"])
@jwt_required()
@trekker_required()
def book_trek_route():

    data = request.get_json()
    response, status_code = book_trek(data)
    return jsonify(response), status_code

# My bookings
@trekker_bp.route("/bookings", methods=["GET"])
@jwt_required()
@trekker_required()
def get_my_bookings():

    response, status_code = get_bookings()
    return jsonify(response), status_code

@trekker_bp.route("/export", methods=["POST"])
@jwt_required()
@trekker_required()
def export_csv():

    response, status = export_history()
    return jsonify(response), status

# Start CSV export
@trekker_bp.route("/export/<filename>", methods=["GET"])
@jwt_required()
@trekker_required()
def download_csv(filename):

    return download_export(filename)

# Check export status
@trekker_bp.route("/export/status/<task_id>", methods=["GET"])
@jwt_required()
@trekker_required()
def export_status_route(task_id):

    response, status = export_status(task_id)
    return jsonify(response), status

@trekker_bp.route("/export/download/<filename>", methods=["GET"])

def download_export_route(filename):

    return download_export(filename)