from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from services.admin_service import *
from utils.decorators import admin_required

from services.admin_service import *

admin_bp = Blueprint("admin", __name__)

# dashboard
@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
@admin_required()
def dashboard_data():

    response, status_code = get_dashboard_data()
    return jsonify(response), status_code

@admin_bp.route("/treks", methods=["GET"])
@jwt_required()
@admin_required()

def get_all_treks():

    response, status_code = get_treks()
    return jsonify(response), status_code

@admin_bp.route("/treks", methods=["POST"])
@jwt_required()
@admin_required()

def add_trek():

    data = request.get_json()
    response, status_code = create_trek(data)
    return jsonify(response), status_code



@admin_bp.route("/treks/<int:trek_id>", methods=["PUT"])
@jwt_required()
@admin_required()
def update_trek_route(trek_id):

    data = request.get_json()
    response, status_code = update_trek(trek_id, data)
    return jsonify(response), status_code

@admin_bp.route("/treks/<int:trek_id>", methods=["DELETE"])
@jwt_required()
@admin_required()

def delete_trek_route(trek_id):

    response, status_code = delete_trek(trek_id)
    return jsonify(response), status_code

# STAFF MANAGEMENT

@admin_bp.route("/staff", methods=["GET"])
@jwt_required()
@admin_required()
def get_all_staff():

    response, status_code = get_staff()
    return jsonify(response), status_code

@admin_bp.route("/staff", methods=["POST"])
@jwt_required()
@admin_required()
def add_staff():

    data = request.get_json()
    response, status_code = create_staff(data)
    return jsonify(response), status_code

@admin_bp.route("/staff/<int:staff_id>", methods=["PUT"])
@jwt_required()
@admin_required()
def update_staff_route(staff_id):

    data = request.get_json()
    response, status_code = update_staff(staff_id, data)
    return jsonify(response), status_code


@admin_bp.route("/staff/<int:staff_id>", methods=["DELETE"])
@jwt_required()
@admin_required()
def delete_staff_route(staff_id):

    response, status_code = delete_staff(staff_id)
    return jsonify(response), status_code

# USERS

@admin_bp.route("/users", methods=["GET"])
@jwt_required()
@admin_required()
def get_all_users():

    response, status_code = get_users()
    return jsonify(response), status_code


@admin_bp.route("/users", methods=["POST"])
@jwt_required()
@admin_required()
def add_user():

    data = request.get_json()
    response, status_code = create_user(data)
    return jsonify(response), status_code


@admin_bp.route("/users/<int:user_id>", methods=["PUT"])
@jwt_required()
@admin_required()
def update_user_route(user_id):

    data = request.get_json()
    response, status_code = update_user(user_id, data)
    return jsonify(response), status_code


@admin_bp.route("/users/<int:user_id>", methods=["DELETE"])
@jwt_required()
@admin_required()
def deactivate_user(user_id):

    response, status_code = delete_user(user_id)
    return jsonify(response), status_code

# bOOKINGS 

@admin_bp.route("/bookings", methods=["GET"])
@jwt_required()
@admin_required()
def get_all_bookings():

    response, status_code = get_bookings()
    return jsonify(response), status_code


@admin_bp.route("/bookings/<int:booking_id>", methods=["PUT"])
@jwt_required()
@admin_required()
def update_booking_route(booking_id):

    data = request.get_json()
    response, status_code = update_booking(booking_id, data)
    return jsonify(response), status_code


@admin_bp.route("/bookings/<int:booking_id>", methods=["DELETE"])
@jwt_required()
@admin_required()
def delete_booking_route(booking_id):

    response, status_code = delete_booking(booking_id)
    return jsonify(response), status_code
