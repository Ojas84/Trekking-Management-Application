from functools import wraps
from flask_jwt_extended import get_jwt_identity
from models import *
from constants import ROLE_ADMIN, ROLE_STAFF, ROLE_TREKKER
from flask import jsonify

def role_required (role): 

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            user_id = get_jwt_identity()
            user = User.query.get(int(user_id))

            if user is None:
                return {"message": "User not found"},404

            if user.role != role:
                return{"message": "Access denied"}, 403
            
            if user is None or not user.is_active:   # or whatever field you use
                return jsonify({
                    "message": "Your account has been deactivated."
                }), 403


            return function(*args, **kwargs)
            
        return wrapper
    return decorator

def admin_required():
    return role_required (ROLE_ADMIN)


def staff_required():
    return role_required(ROLE_STAFF)

def trekker_required():
    return role_required(ROLE_TREKKER)
