from models  import User 
from extensions import db 
from constants import ROLE_ADMIN, ROLE_STAFF, ROLE_TREKKER
from flask_jwt_extended import create_access_token

def register_user(data):

    name= data.get("name") 
    email  = data.get("email") 
    password = data.get("password" ) 

    if not name or not email or not  password: 
        return { "message": "All feilds are required"}, 400 

    existing_user= User.query.filter_by(email=email).first()
    if existing_user:
        return {"message": "Email aldready registerd"}, 409

    user=  User( 
        name =name, 
        email=email, 
        role=ROLE_TREKKER
    )

    user.set_password(password) 
    db.session.add(user)
    db.session.commit()
    return {
        "message": "Registration successful"
    }, 201

def login_user(data): 

    email= data.get ("email") 
    password = data.get("password" ) 

    if not email  or not password: 
        return{"message": "Email and password are required"}, 400

    user = User.query.filter_by(email=email).first()

    if user is None:
        return {
            "message": "Invalid E-Mail"
        }, 401

    if not user.check_password(password):
        return {
            "message": "Invalid Passcode"
        },401
    access_token =create_access_token(
        identity = str(user.user_id)
    ) 

    return {
        "message": "Login successful",
        "access_token": access_token,
        "user": {
            "name": user.name,
            "id": user.user_id,
            "email": user.email,
            "role": user.role
        }
    }, 200