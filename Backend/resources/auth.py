from flask import Blueprint, request, jsonify
from services.auth_services import *
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import *
from utils.decorators import admin_required, staff_required, trekker_required

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():

    data= request.get_json()
    response, status_code = register_user(data)

    return jsonify(response), status_code

@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()
    response,status_code = login_user(data)
    return jsonify(response),status_code

@auth_bp.route("/profile", methods =["GET"] )
@jwt_required()

def profile(): 

    user_id= get_jwt_identity() 
    user = User.query.get(int(user_id)) 

    if user is None : 
        return { "message": "User not found" }, 404 

    return {
        "id": user.user_id,
        "name": user.name,
        "email": user.email,
        "role": user.role
    }, 200

#test routes

@auth_bp.route("/admin-test", methods=["GET"])
@jwt_required()
@admin_required()
def admin_test():
    return {
        "message": "Welcome Admin"
    }, 200

@auth_bp.route("/staff-test", methods=["GET"])
@jwt_required()
@staff_required()
def staff_test():
    return {
        "message": "Welcome Staff"
    }, 200

@auth_bp.route("/trekker-test", methods=["GET"])
@jwt_required()
@trekker_required()
def trekker_test():
    return {
        "message": "Welcome Trekker"
    }, 200