from app import app
from extensions import db
from models import  User
from werkzeug.security  import generate_password_hash

with app.app_context():
    db.create_all()
    
    admin= User.query.filter_by(role="admin").first()

    if admin is None: 
        admin = User( 
            name ="Admin", 
            email="admin@tma.com",
            password_hash = generate_password_hash("admin123" ) , 
            role="admin"
        )

        db.session.add(admin) 
        db.session.commit() 
