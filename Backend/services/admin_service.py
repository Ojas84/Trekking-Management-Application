from datetime import datetime

from extensions import db, cache
from models import Trek, User, StaffProfile, Booking
from werkzeug.security import generate_password_hash

# Dashboard data (cached for 1 minute)
@cache.cached(timeout=60)
def get_dashboard_data():

    total_treks = Trek.query.count()
    total_staff = User.query.filter(User.role == "staff",User.is_active == True).count()
    total_users = User.query.filter(User.role == "trekker",User.is_active == True).count()
    total_bookings = Booking.query.count()

    recent_bookings = db.session.query(
        Booking,
        User,
        Trek
    ).join(
        User, Booking.user_id == User.user_id
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).order_by(
        Booking.booking_date.desc()
    ).limit(5).all()

    recent_activity = []

    for booking, user, trek in recent_bookings:

        recent_activity.append({
            "user": user.name,
            "trek": trek.name,
            "status": booking.booking_status,
            "date": booking.booking_date.strftime("%Y-%m-%d")
        })

    trek_availability = []

    treks = Trek.query.all()

    for trek in treks:

        trek_availability.append({
            "name": trek.name,
            "total_slots": trek.total_slots,
            "available_slots": trek.available_slots
        })

    return {
        "total_treks": total_treks,
        "total_staff": total_staff,
        "total_users": total_users,
        "total_bookings": total_bookings,
        "recent_activity": recent_activity,
        "trek_availability": trek_availability
    }, 200

# Create a new trek
def create_trek(data):

    name = data.get("trek_name")
    location = data.get("location")
    difficulty = data.get("difficulty")
    duration = data.get("duration")
    start_date = data.get("start_date")
    end_date = data.get("end_date")
    total_slots = data.get("total_slots")

    if (
        not name or
        not location or
        not difficulty or
        not duration or
        not start_date or
        not end_date or
        not total_slots
    ):
        return {
            "message": "All fields are required."
        }, 400

    try:

        trek = Trek(
            name=name,
            location=location,
            difficulty=difficulty,
            duration=int(duration),
            total_slots=int(total_slots),
            available_slots=int(total_slots),

            start_date=datetime.strptime(
                start_date,
                "%Y-%m-%d"
            ).date(),

            end_date=datetime.strptime(
                end_date,
                "%Y-%m-%d"
            ).date(),

            assigned_staff_id = data.get("assigned_staff_id"),
            status="Open"
        )

        db.session.add(trek)
        db.session.commit()
        cache.clear()

        return {"message": "Trek created successfully."}, 201

    except Exception as error:

        db.session.rollback()

        return {
            "message": str(error)
        }, 500


# Return all treks
@cache.cached(timeout=300)
def get_treks():

    treks = Trek.query.all()
    trek_list = []

    for trek in treks:

        trek_list.append({

            "id": trek.trek_id,
            "name": trek.name,
            "location": trek.location,
            "difficulty": trek.difficulty,
            "duration": trek.duration,
            "start_date": trek.start_date.strftime("%Y-%m-%d"),
            "end_date": trek.end_date.strftime("%Y-%m-%d"),
            "total_slots": trek.total_slots,
            "available_slots": trek.available_slots,
            "status": trek.status,
            "assigned_staff_id": trek.assigned_staff_id

        })

    return trek_list, 200

# Update trek details
def update_trek(trek_id, data):

    trek = Trek.query.get(trek_id)
    if trek is None:
        return {
            "message": "Trek not found."
        }, 404

    trek.name = data.get("trek_name")
    trek.location = data.get("location")
    trek.difficulty = data.get("difficulty")
    trek.duration = int(data.get("duration"))
    trek.assigned_staff_id = int(data.get("assigned_staff_id"))

    new_total = int(data.get("total_slots"))
    booked = trek.total_slots - trek.available_slots
    if new_total < booked:

      return {
        "message": "Total slots cannot be less than booked participants."
    }, 400

    trek.total_slots = new_total
    trek.available_slots = new_total - booked

    trek.start_date = datetime.strptime(
        data.get("start_date"),
        "%Y-%m-%d"
    ).date()

    trek.end_date = datetime.strptime(
        data.get("end_date"),
        "%Y-%m-%d"
    ).date()

    db.session.commit()
    cache.clear()

    return {
      "message": "Trek updated successfully."
    }, 200
    

# Remove trek
def delete_trek(trek_id):

    trek = Trek.query.get(trek_id)

    if trek is None:
        return {
            "message": "Trek not found."
        }, 404

    # Check if any booking exists for this trek
    existing_booking = Booking.query.filter_by(
        trek_id=trek_id
    ).first()

    if existing_booking:
        return {
            "message": "Cannot delete trek because bookings already exist."
        }, 400

    db.session.delete(trek)
    db.session.commit()

    cache.clear()

    return {
        "message": "Trek deleted successfully."
    }, 200

# Create new staff member
def create_staff(data):

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    if not name or not email or not password:
        return {
            "message": "All fields are required."
        }, 400

    existing_user = User.query.filter_by(
        email=email
    ).first()

    if existing_user:
        return {
            "message": "Email already exists."
        }, 400

    try:
        user = User(
            name=name,
            email=email,
            role="staff"
        )
        user.set_password(password)
        db.session.add(user)

        # Get user id before commit
        db.session.flush()

        staff = StaffProfile(
            user_id=user.user_id
        )

        db.session.add(staff)
        db.session.commit()
        cache.clear()

        return {
            "message": "Staff added successfully."
        }, 201

    except Exception as error:
        db.session.rollback()
        return {
            "message": str(error)
        }, 500


# Return all staff members
def get_staff():

    staff_members = db.session.query(
        StaffProfile,
        User
    ).join(
        User,
        StaffProfile.user_id == User.user_id
    ).all()

    staff_list = []

    for staff, user in staff_members:
        staff_list.append({

            "staff_id": staff.staff_id,
            "name": user.name,
            "email": user.email

        })

    return staff_list, 200

# Update staff details
def update_staff(staff_id, data):

    staff = StaffProfile.query.get(staff_id)

    if staff is None:
        return {
            "message": "Staff not found."
        }, 404

    user = User.query.get(staff.user_id)

    user.name = data.get("name")
    user.email = data.get("email")

    password = data.get("password")

    if password:
        user.set_password(password)

    db.session.commit()

    return {
        "message": "Staff updated successfully."
    }, 200


# Delete staff account
def delete_staff(staff_id):

    staff = StaffProfile.query.get(staff_id)

    if staff is None:
        return {
            "message": "Staff not found."
        }, 404

    user = User.query.get(staff.user_id)

    db.session.delete(staff)
    db.session.delete(user)

    db.session.commit()

    return {
        "message": "Staff deleted successfully."
    }, 200

#Fetch all users
def get_users():

    users = User.query.filter_by(is_active=True).all()

    user_list = []

    for user in users:
        user_list.append({
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "role": user.role,
            "is_active": user.is_active
        })

    return user_list, 200

#create users
def create_user(data):

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    role = data.get("role")

    if (
        not name or
        not email or
        not password or
        not role
    ):
        return {
            "message": "All fields are required."
        }, 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return {
            "message": "Email already exists."
        }, 400

    try:

        user = User(
            name=name,
            email=email,
            role=role
        )

        user.set_password(password)

        db.session.add(user)
        db.session.flush()

        # Create staff profile automatically
        if role == "staff":

            staff = StaffProfile(user_id=user.user_id)
            db.session.add(staff)

        db.session.commit()

        return {
            "message": "User created successfully."
        }, 201

    except Exception as error:

        db.session.rollback()

        return {
            "message": str(error)
        }, 500


def update_user(user_id, data):

    user = User.query.get(user_id)

    if user is None:
        return {
            "message": "User not found."
        }, 404

    existing_user = User.query.filter(
        User.email == data.get("email"),
        User.user_id != user.user_id
    ).first()

    if existing_user:
        return {
            "message": "Email already exists."
        }, 400

    old_role = user.role

    user.name = data.get("name")
    user.email = data.get("email")
    user.role = data.get("role")

    password = data.get("password")

    if password:
        user.set_password(password)

    # Handle staff profile creation/removal
    if old_role != "staff" and user.role == "staff":

        staff = StaffProfile(user_id=user.user_id)
        db.session.add(staff)

    elif old_role == "staff" and user.role != "staff":

        staff = StaffProfile.query.filter_by(
            user_id=user.user_id
        ).first()

        if staff:

            assigned_trek = Trek.query.filter_by(
                assigned_staff_id=staff.staff_id
            ).first()

            if assigned_trek:
                return {
                    "message": "Staff is assigned to one or more treks. Reassign the treks before changing the role."
                }, 400

            db.session.delete(staff)

    db.session.commit()

    return {
        "message": "User updated successfully."
    }, 200


def delete_user(user_id):

    user = User.query.get(user_id)

    if user is None:
        return {
            "message": "User not found."
        }, 404

    user.is_active = False

    db.session.commit()

    return {
        "message": "User deactivated successfully."
    }, 200

# get all bookings
def get_bookings():

    bookings = db.session.query(
        Booking,
        User,
        Trek
    ).join(
        User, Booking.user_id == User.user_id
    ).join(
        Trek, Booking.trek_id == Trek.trek_id
    ).all()

    booking_list = []

    for booking, user, trek in bookings:

        booking_list.append({
            "booking_id": booking.booking_id,
            "user": user.name,
            "trek": trek.name,
            "booking_date": booking.booking_date.strftime("%Y-%m-%d"),
            "booking_status": booking.booking_status
        })

    return booking_list, 200


def update_booking(booking_id, data):

    booking = Booking.query.get(booking_id)

    if booking is None:
        return {
            "message": "Booking not found."
        }, 404

    new_status = data.get(
        "booking_status",
        booking.booking_status
    )

    # Restore slot if booking is cancelled
    if (
        new_status == "Cancelled" and
        booking.booking_status != "Cancelled"
    ):
        booking.trek.available_slots += 1

    # Reduce slot if cancelled booking is booked again
    elif (
        new_status == "Booked" and
        booking.booking_status == "Cancelled"
    ):

        if booking.trek.available_slots <= 0:
            return {
                "message": "No slots available."
            }, 400

        booking.trek.available_slots -= 1

    booking.booking_status = new_status

    db.session.commit()

    return {
        "message": "Booking updated successfully."
    }, 200


def delete_booking(booking_id):

    booking = Booking.query.get(booking_id)

    if booking is None:
        return {
            "message": "Booking not found."
        }, 404

    booking.booking_status = "Cancelled"

    db.session.commit()

    return {
        "message": "Booking cancelled successfully."
    }, 200

