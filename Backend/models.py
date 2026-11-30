from datetime import datetime
from extensions import db 
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ =  "users"

    user_id= db.Column (db.Integer, primary_key=True, autoincrement=True ) 
    name =db.Column(db.String(100),nullable=False) 
    password_hash = db.Column(db.String(255), nullable= False)
    role = db.Column (db.String(20) , nullable=False) 
    email =db.Column(db.String(120), unique=True, nullable=False) 
    is_active  = db.Column(db.Boolean, default=True) 
    created_at =  db.Column(db.DateTime, default=datetime.utcnow) 
    updated_at= db.Column ( db.DateTime,default=datetime.utcnow, onupdate=datetime.utcnow) 

    def set_password (self, password ): 
     self.password_hash= generate_password_hash(password) 

    def check_password(self, password): 
     return check_password_hash (self.password_hash , password) 
    

    bookings = db.relationship( "Booking", backref="user",lazy=True ) 
    staff_profile= db.relationship("StaffProfile",backref ="user", uselist=False) 

    


class StaffProfile(db.Model):
    __tablename__ = "staff_profiles" 

    staff_id = db.Column(db.Integer, primary_key=True, autoincrement=True) 
    user_id =db.Column (db.Integer, db.ForeignKey("users.user_id"),  unique=True, nullable=False ) 
    created_at = db.Column(db.DateTime,default=datetime.utcnow) 
    updated_at =db.Column( db.DateTime ,default=datetime.utcnow, onupdate=datetime.utcnow) 

     
    treks =db.relationship("Trek", backref="staff", lazy=True) 


class Trek(db.Model):
    __tablename__ = "treks"

    trek_id= db.Column(db.Integer, primary_key=True, autoincrement=True) 
    name = db.Column(db.String(100), nullable=False) 
    location = db.Column (db.String(20), nullable=False )  
    duration = db.Column (db.Integer, nullable=False)
    total_slots = db.Column(db.Integer, nullable=False )
    available_slots =db.Column(db.Integer, nullable=False)
    status=db.Column(db.String(20), nullable=False, default="Pending") 
    start_date = db.Column(db.Date, nullable=False)
    end_date= db.Column(db.Date, nullable=False)
    difficulty= db.Column(db.String(20), nullable=False)
    assigned_staff_id = db.Column (db.Integer, db.ForeignKey("staff_profiles.staff_id"), nullable=False ) 
    created_at =db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column( db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow ) 

    is_active = db.Column(db.Boolean, default=True)

    bookings =db.relationship("Booking", backref="trek", lazy=True) 


class Booking(db.Model):
    __tablename__ = "bookings"

    # Prevent a user from booking the same trek more than once
    __table_args__ = (
        db.UniqueConstraint("user_id", "trek_id", name="unique_user_trek"),
    )

    booking_id= db.Column(db.Integer , primary_key=True,autoincrement=True ) 
    user_id =db.Column(db.Integer,  db.ForeignKey("users.user_id"), nullable=False) 
    trek_id = db.Column(db.Integer, db.ForeignKey("treks.trek_id"), nullable=False) 
    booking_status = db.Column( db.String(20), nullable=False, default="Booked") 
    created_at = db.Column(db.DateTime,default=datetime.utcnow) 
    updated_at =db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow )  
    booking_date = db.Column(db.Date, default=datetime.utcnow) 


